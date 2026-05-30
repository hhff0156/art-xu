"""comfyui_client.py — Thin async wrapper around ComfyUI's HTTP API.

ComfyUI exposes:
  POST /prompt              {prompt: <workflow_json>, client_id: ...} → {prompt_id, ...}
  GET  /history/{prompt_id} → {prompt_id: {outputs: {<node_id>: {images: [...]}}}}
  GET  /view?filename=...&subfolder=...&type=output → image bytes
  POST /upload/image        multipart → {name: ...}

We submit a workflow, poll /history until the prompt completes, then download
the output images.
"""
from __future__ import annotations

import asyncio
import logging
from typing import Any

import httpx

log = logging.getLogger("comfyui-mcp.comfyui_client")


class ComfyUIClient:
    def __init__(self, ip: str, port: int = 8188):
        self.base = f"http://{ip}:{port}"

    async def submit(self, workflow: dict, client_id: str) -> str:
        """Submit a workflow to ComfyUI, return its prompt_id."""
        async with httpx.AsyncClient(timeout=30.0) as c:
            r = await c.post(
                f"{self.base}/prompt",
                json={"prompt": workflow, "client_id": client_id},
            )
            r.raise_for_status()
            data = r.json()
            return data["prompt_id"]

    async def wait_for(self, prompt_id: str, timeout_s: int = 600, poll_s: float = 1.5) -> list[dict]:
        """Poll /history until the prompt completes; return list of image metadata.

        Each image dict has: {filename, subfolder, type}.
        """
        deadline = asyncio.get_event_loop().time() + timeout_s
        async with httpx.AsyncClient(timeout=30.0) as c:
            while True:
                if asyncio.get_event_loop().time() > deadline:
                    raise TimeoutError(f"ComfyUI prompt {prompt_id} timed out after {timeout_s}s")

                r = await c.get(f"{self.base}/history/{prompt_id}")
                r.raise_for_status()
                history = r.json()

                if prompt_id in history:
                    entry = history[prompt_id]
                    status = entry.get("status", {})
                    if status.get("status_str") == "error":
                        msgs = status.get("messages", [])
                        raise RuntimeError(f"ComfyUI execution error: {msgs}")

                    outputs = entry.get("outputs", {})
                    images: list[dict] = []
                    for node_id, node_out in outputs.items():
                        for img in node_out.get("images", []):
                            images.append(img)
                    if images:
                        return images

                await asyncio.sleep(poll_s)

    async def download(self, image_meta: dict) -> bytes:
        """Download an output image's bytes via /view."""
        async with httpx.AsyncClient(timeout=120.0) as c:
            r = await c.get(
                f"{self.base}/view",
                params={
                    "filename": image_meta["filename"],
                    "subfolder": image_meta.get("subfolder", ""),
                    "type": image_meta.get("type", "output"),
                },
            )
            r.raise_for_status()
            return r.content

    async def queue_size(self) -> int:
        async with httpx.AsyncClient(timeout=10.0) as c:
            r = await c.get(f"{self.base}/queue")
            r.raise_for_status()
            data = r.json()
            return len(data.get("queue_running", [])) + len(data.get("queue_pending", []))
