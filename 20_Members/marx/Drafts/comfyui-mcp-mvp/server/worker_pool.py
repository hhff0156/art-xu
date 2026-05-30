"""worker_pool.py — 5+1 ComfyUI worker pool with simple load balancing.

Design
------
- Each worker is a remote ComfyUI HTTP API (port 8188 by default).
- One worker can be tagged `role: core` (the 3090 24GB box) — this one
  handles FLUX fp16 + LoRA training; SDXL tasks avoid it unless overloaded.
- `acquire(model)` picks the least-loaded worker that can run the given model.
- `ensure_lora(url)` / `ensure_image(url)` downloads the asset to the worker's
  local ComfyUI directory if not already present (idempotent, content-hashed).

Concurrency
-----------
- Each worker has `max_concurrent` slots (default 1 for SDXL, 2 for core 3090).
- `acquire()` is async and waits if all matching workers are saturated.
"""
from __future__ import annotations

import asyncio
import hashlib
import logging
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional
import urllib.parse

import httpx

log = logging.getLogger("comfyui-mcp.worker_pool")


@dataclass
class Worker:
    name: str
    ip: str
    port: int = 8188
    role: str = "sdxl"           # "sdxl" | "sdxl-cn" | "sdxl-ip" | "flux-q4" | "core"
    max_concurrent: int = 1
    comfy_models_dir: str = ""   # absolute path on the worker (SMB-mounted or shared) — optional
    # runtime
    _active: int = field(default=0, init=False)
    _lock: asyncio.Semaphore = field(init=False)

    def __post_init__(self):
        self._lock = asyncio.Semaphore(self.max_concurrent)

    @property
    def base_url(self) -> str:
        return f"http://{self.ip}:{self.port}"

    def can_run(self, model: str) -> bool:
        """Whether this worker accepts a given model class."""
        if model == "flux-fp16":
            return self.role == "core"
        if model == "flux-q4":
            return self.role in {"flux-q4", "core"}
        # sdxl
        return self.role in {"sdxl", "sdxl-cn", "sdxl-ip", "core"}

    async def ensure_lora(self, cos_url: str) -> str:
        """Make sure the LoRA file is loadable on this worker; return its filename
        (relative to ComfyUI's models/loras/ dir, the form ComfyUI expects)."""
        return await _ensure_remote_file(self, cos_url, subdir="loras", suffix=".safetensors")

    async def ensure_image(self, cos_url: str) -> str:
        """Make sure a reference image (ControlNet input / IP-Adapter ref) is on
        the worker; return the filename ComfyUI's LoadImage node needs."""
        return await _ensure_remote_file(self, cos_url, subdir="input", suffix="")


class WorkerPool:
    def __init__(self, workers: list[Worker], lora_cache_dir: Path):
        self.workers = workers
        self.lora_cache_dir = lora_cache_dir
        self._lock = asyncio.Lock()

    def get_core(self) -> Optional[Worker]:
        for w in self.workers:
            if w.role == "core":
                return w
        return None

    async def acquire(self, model: str, job_id: str = "") -> Worker:
        """Pick the least-loaded worker that can run `model` and reserve a slot."""
        while True:
            candidates = [w for w in self.workers if w.can_run(model)]
            if not candidates:
                raise RuntimeError(f"No worker can run model={model}")

            # Prefer non-core for SDXL (keep core free for FLUX/LoRA training).
            if model == "sdxl":
                non_core = [w for w in candidates if w.role != "core"]
                if non_core:
                    candidates = non_core

            # Pick least loaded.
            candidates.sort(key=lambda w: (w._active, w.name))
            picked = candidates[0]

            # Try to grab a slot non-blocking; if pool saturated, wait then retry.
            try:
                # Use semaphore-style acquire with timeout=0 (non-blocking check)
                acquired = picked._lock.locked() is False or picked._active < picked.max_concurrent
                if acquired:
                    await picked._lock.acquire()
                    picked._active += 1
                    log.debug("[%s] acquired %s (active=%d/%d)",
                              job_id, picked.name, picked._active, picked.max_concurrent)
                    return picked
            except Exception:
                pass

            # All saturated → wait briefly then retry.
            await asyncio.sleep(0.5)

    def release(self, worker: Worker) -> None:
        worker._active = max(0, worker._active - 1)
        try:
            worker._lock.release()
        except ValueError:
            pass  # already released
        log.debug("released %s (active=%d)", worker.name, worker._active)

    def status(self) -> dict:
        return {
            "workers": [
                {
                    "name": w.name,
                    "ip": w.ip,
                    "role": w.role,
                    "active": w._active,
                    "capacity": w.max_concurrent,
                    "url": w.base_url,
                }
                for w in self.workers
            ],
        }


# ---------- helpers ----------

async def _ensure_remote_file(worker: Worker, cos_url: str, subdir: str, suffix: str) -> str:
    """Ensure a file from COS is present in the worker's ComfyUI directory.

    Strategy
    --------
    Each worker exposes a small helper endpoint /ensure_asset (provided by our
    comfyui-mcp-agent sidecar, see workers/install_comfyui.py). The sidecar
    downloads the file on the worker side and returns the local filename.

    Falls back to ComfyUI's built-in /upload/image for image inputs.
    """
    # Hash-based dedup filename.
    h = hashlib.sha1(cos_url.encode()).hexdigest()[:12]
    # Try to preserve original extension.
    parsed = urllib.parse.urlparse(cos_url)
    orig_name = os.path.basename(parsed.path)
    ext = os.path.splitext(orig_name)[1] or suffix or ".bin"
    target_name = f"vault-{h}{ext}"

    async with httpx.AsyncClient(timeout=120.0) as client:
        # Ask the worker sidecar to download (idempotent).
        try:
            r = await client.post(
                f"{worker.base_url.rsplit(':', 1)[0]}:8189/ensure_asset",
                json={"url": cos_url, "subdir": subdir, "filename": target_name},
            )
            if r.status_code == 200:
                return r.json()["filename"]
        except httpx.ConnectError:
            log.warning("Worker %s has no sidecar on :8189; falling back", worker.name)

        # Fallback: download here, then POST to ComfyUI's /upload/image (image inputs only).
        if subdir == "input":
            r = await client.get(cos_url)
            r.raise_for_status()
            files = {"image": (target_name, r.content, "image/png")}
            up = await client.post(f"{worker.base_url}/upload/image", files=files)
            up.raise_for_status()
            return up.json()["name"]

        raise RuntimeError(
            f"Worker {worker.name} lacks the comfyui-mcp-agent sidecar at :8189; "
            f"cannot push LoRA. Install workers/install_comfyui.py on this worker."
        )
