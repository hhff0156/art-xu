"""comfyui-mcp · FastMCP (MCP Streamable HTTP) server.

Architecture
------------
Claudian (Mac) → HTTP /mcp (MCP Streamable HTTP, Bearer auth)
              → this server (on 3090 core machine)
              → dispatches to ComfyUI workers (5+1)
              → uploads results to Tencent COS
              → returns COS URLs

This server is stateless w.r.t. the vault — Claudian passes all needed
context (prompt, LoRA URLs, ControlNet image URLs, ...) in each call.

Protocol
--------
Real MCP over **Streamable HTTP**, served by FastMCP. FastMCP handles the
initialize handshake, the `mcp-session-id` header, and SSE framing — so this is
wire-compatible with BOTH the studios' `lib/vault-media.ts` MCP client AND Claude
Code's own built-in `type: http` MCP client. (The previous build was a bare
FastAPI JSON-RPC service that neither client could complete a handshake against;
this rewrite makes the "调用方式跟 vault-media 一样 / 同构" claim actually true.)

Endpoints (one Starlette app, exported as module-level `app` for run.py/uvicorn):
  /mcp                — MCP Streamable HTTP (FastMCP)
  GET /health         — liveness probe (unauthenticated, for LAN probes)
  GET /workers        — debug view of worker pool (unauthenticated)

Auth
----
Static Bearer token (config.auth.token), enforced by a pure-ASGI middleware on
the /mcp path. FastMCP's own auth providers are OAuth-oriented; for a LAN static
token a tiny ASGI guard is simpler and — crucially — does not buffer/​break the
SSE stream the way a Starlette BaseHTTPMiddleware would.

Tools exposed (logic identical to the prior build; only the transport changed):
  comfyui_generate_image  — SDXL / FLUX inference with LoRA + ControlNet + IP-Adapter
  comfyui_train_lora      — kick off LoRA training on core machine (long-running; MVP stub)
  comfyui_queue_status    — show worker pool state

VALIDATION TODO (cannot be exercised off the core machine — no fastmcp / ComfyUI
/ config.yaml here; verify on deploy):
  - `pip install -r requirements.txt` (pulls fastmcp).
  - Confirm the installed fastmcp exposes `mcp.http_app(path=...)`, `@mcp.tool`,
    and `@mcp.custom_route(...)` (pinned fastmcp>=2.3,<3). If the API differs in
    your version, adjust the three call sites below — the handler bodies need no
    change.
  - `python run.py` still launches `comfyui_mcp:app`.
  - Smoke test per docs/部署指南.md (now sends `Accept: text/event-stream` and
    reads back `mcp-session-id`).
"""
from __future__ import annotations

import logging
import os
import uuid
from pathlib import Path
from typing import Annotated

import yaml
from pydantic import Field
from fastmcp import FastMCP
from starlette.responses import JSONResponse

from comfyui_client import ComfyUIClient
from cos_uploader import CosUploader
from worker_pool import Worker, WorkerPool
from workflow_builder import build_sdxl_workflow, build_flux_workflow

# ---------- config ----------

CONFIG_PATH = Path(os.environ.get("COMFYUI_MCP_CONFIG", "config.yaml"))
if not CONFIG_PATH.exists():
    raise SystemExit(f"Config not found: {CONFIG_PATH}. Copy config.example.yaml and edit.")

with CONFIG_PATH.open(encoding="utf-8") as f:
    CONFIG = yaml.safe_load(f)

AUTH_TOKEN: str = CONFIG["auth"]["token"]
WORKERS_CFG: list[dict] = CONFIG["workers"]
COS_CFG: dict = CONFIG["cos"]
LORA_CACHE_DIR = Path(CONFIG.get("lora_cache_dir", "./lora_cache")).resolve()
LORA_CACHE_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
log = logging.getLogger("comfyui-mcp")

# ---------- runtime state ----------

worker_pool = WorkerPool(
    workers=[Worker(**w) for w in WORKERS_CFG],
    lora_cache_dir=LORA_CACHE_DIR,
)
cos = CosUploader(**COS_CFG)

mcp = FastMCP(name="comfyui-mcp")

# ---------- MCP tools (thin signatures → preserved handlers) ----------


@mcp.tool
async def comfyui_generate_image(
    prompt: Annotated[str, Field(description="Positive prompt. Include LoRA trigger words.")],
    negative_prompt: str = "",
    width: int = 1024,
    height: int = 1024,
    lora_urls: Annotated[list[str] | None, Field(description="COS URLs of LoRA safetensors to load, in order.")] = None,
    lora_strengths: Annotated[list[float] | None, Field(description="Strength per LoRA (default 1.0 each).")] = None,
    controlnet: Annotated[
        list[dict] | None,
        Field(description="ControlNet inputs: [{type: depth|canny|pose|lineart|tile, image_url, strength?}]."),
    ] = None,
    ip_adapter_image_url: Annotated[str | None, Field(description="Optional IP-Adapter reference image URL.")] = None,
    model: Annotated[str, Field(description="Base model: sdxl | flux-q4 | flux-fp16 (flux-fp16 routes to the 3090 core).")] = "sdxl",
    count: int = 4,
    seed: int = -1,
    steps: int = 25,
    cfg: float = 7.0,
) -> dict:
    """Generate images via the local ComfyUI cluster (5×SDXL workers + 1×3090 core
    for FLUX). Supports SDXL/FLUX with LoRA stacks, ControlNet (depth/canny/pose/
    lineart), and IP-Adapter. Returns Tencent COS URLs of the generated images."""
    return await handle_generate_image({
        "prompt": prompt,
        "negative_prompt": negative_prompt,
        "width": width,
        "height": height,
        "lora_urls": lora_urls,
        "lora_strengths": lora_strengths,
        "controlnet": controlnet,
        "ip_adapter_image_url": ip_adapter_image_url,
        "model": model,
        "count": count,
        "seed": seed,
        "steps": steps,
        "cfg": cfg,
    })


@mcp.tool
async def comfyui_train_lora(
    name: Annotated[str, Field(description="LoRA name; also used as filename and trigger.")],
    trigger_word: str,
    reference_image_urls: Annotated[list[str], Field(description="10–30 training images, COS URLs.")],
    base_model: str = "sdxl",
    rank: int = 16,
    steps: int = 1500,
    learning_rate: float = 1e-4,
) -> dict:
    """Kick off a LoRA training job on the 3090 core machine. Long-running
    (30 min – 2 h). Returns a job_id; poll comfyui_queue_status for progress."""
    return await handle_train_lora({
        "name": name,
        "trigger_word": trigger_word,
        "reference_image_urls": reference_image_urls,
        "base_model": base_model,
        "rank": rank,
        "steps": steps,
        "learning_rate": learning_rate,
    })


@mcp.tool
async def comfyui_queue_status() -> dict:
    """Return current worker pool status: who is busy, who is idle, queued jobs."""
    return await handle_queue_status()


# ---------- debug / liveness routes (unauthenticated; LAN probes) ----------


@mcp.custom_route("/health", methods=["GET"])
async def health(request):
    return JSONResponse({"status": "ok", "workers": len(worker_pool.workers)})


@mcp.custom_route("/workers", methods=["GET"])
async def workers_debug(request):
    return JSONResponse(worker_pool.status())


# ---------- tool implementations (verbatim from the prior build) ----------


async def handle_generate_image(args: dict) -> dict:
    model = args.get("model", "sdxl")
    count = int(args.get("count", 4))
    job_id = uuid.uuid4().hex[:8]
    log.info("[%s] generate_image model=%s count=%s", job_id, model, count)

    worker = await worker_pool.acquire(model=model, job_id=job_id)
    log.info("[%s] picked worker=%s (%s)", job_id, worker.name, worker.ip)

    try:
        # Ensure LoRAs are present on the worker (download + cache if needed).
        local_lora_names: list[str] = []
        for url in args.get("lora_urls", []) or []:
            name = await worker.ensure_lora(url)
            local_lora_names.append(name)

        # Ensure ControlNet ref images are downloadable by worker (just pass URLs through).
        controlnet_inputs = []
        for cn in args.get("controlnet", []) or []:
            local_img = await worker.ensure_image(cn["image_url"])
            controlnet_inputs.append({
                "type": cn["type"],
                "image": local_img,
                "strength": float(cn.get("strength", 0.8)),
            })

        ip_adapter_image = None
        if args.get("ip_adapter_image_url"):
            ip_adapter_image = await worker.ensure_image(args["ip_adapter_image_url"])

        # Build workflow JSON for ComfyUI.
        if model.startswith("flux"):
            workflow = build_flux_workflow(
                prompt=args["prompt"],
                negative=args.get("negative_prompt", ""),
                width=int(args.get("width", 1024)),
                height=int(args.get("height", 1024)),
                lora_names=local_lora_names,
                lora_strengths=args.get("lora_strengths") or [1.0] * len(local_lora_names),
                controlnet=controlnet_inputs,
                count=count,
                seed=int(args.get("seed", -1)),
                steps=int(args.get("steps", 25)),
                cfg=float(args.get("cfg", 1.0)),  # FLUX usually 1.0
                quantized=(model == "flux-q4"),
            )
        else:
            workflow = build_sdxl_workflow(
                prompt=args["prompt"],
                negative=args.get("negative_prompt", ""),
                width=int(args.get("width", 1024)),
                height=int(args.get("height", 1024)),
                lora_names=local_lora_names,
                lora_strengths=args.get("lora_strengths") or [1.0] * len(local_lora_names),
                controlnet=controlnet_inputs,
                ip_adapter_image=ip_adapter_image,
                count=count,
                seed=int(args.get("seed", -1)),
                steps=int(args.get("steps", 25)),
                cfg=float(args.get("cfg", 7.0)),
            )

        # Submit and wait.
        client = ComfyUIClient(worker.ip, worker.port)
        comfy_job = await client.submit(workflow, client_id=job_id)
        log.info("[%s] submitted to ComfyUI: prompt_id=%s", job_id, comfy_job)

        image_files = await client.wait_for(comfy_job, timeout_s=600)
        log.info("[%s] got %d images", job_id, len(image_files))

        # Download from worker → upload to COS.
        cos_urls: list[str] = []
        for img_meta in image_files:
            local_bytes = await client.download(img_meta)
            url = await cos.upload_bytes(
                data=local_bytes,
                filename=f"comfyui-local/{job_id}-{img_meta['filename']}",
                content_type="image/png",
            )
            cos_urls.append(url)

        return {
            "urls": cos_urls,
            "job_id": job_id,
            "worker": worker.name,
            "model": model,
            "count": len(cos_urls),
        }
    finally:
        worker_pool.release(worker)


async def handle_train_lora(args: dict) -> dict:
    # Stub for MVP — wires up the training service on the core machine.
    # The actual training runs kohya_ss or OneTrainer in a subprocess on the
    # core machine and uploads the resulting .safetensors to COS.
    core = worker_pool.get_core()
    if core is None:
        raise RuntimeError("No core machine configured (need a 24GB+ worker tagged 'core').")
    job_id = uuid.uuid4().hex[:8]
    log.info("[%s] train_lora queued: %s (base=%s, %d refs)",
             job_id, args["name"], args.get("base_model", "sdxl"), len(args["reference_image_urls"]))
    # TODO: actually launch training subprocess; return job_id immediately.
    return {
        "job_id": job_id,
        "status": "queued",
        "estimated_minutes": 60 if args.get("base_model") == "sdxl" else 120,
        "worker": core.name,
        "note": "MVP stub — training subprocess to be wired in W4-W5.",
    }


async def handle_queue_status() -> dict:
    return worker_pool.status()


# ---------- ASGI app (Bearer-guarded MCP at /mcp; exported for uvicorn) ----------


class _BearerGuard:
    """Pure-ASGI middleware: require `Authorization: Bearer <token>` on /mcp.

    Pure-ASGI (not Starlette BaseHTTPMiddleware) so it never buffers the MCP SSE
    stream. Non-/mcp paths (and non-http scopes like lifespan) pass straight
    through, leaving /health and /workers open for LAN probes.
    """

    def __init__(self, app, token: str):
        self.app = app
        self.token = token

    async def __call__(self, scope, receive, send):
        if scope.get("type") == "http" and scope.get("path", "").rstrip("/") == "/mcp":
            headers = dict(scope.get("headers") or [])
            auth = headers.get(b"authorization", b"").decode()
            if auth != f"Bearer {self.token}":
                await JSONResponse({"error": "Unauthorized"}, status_code=401)(scope, receive, send)
                return
        await self.app(scope, receive, send)


# FastMCP builds the Streamable-HTTP Starlette app (with its session-manager
# lifespan). Wrap it with the Bearer guard; run.py imports `comfyui_mcp:app`.
app = _BearerGuard(mcp.http_app(path="/mcp"), AUTH_TOKEN)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("comfyui_mcp:app", host="0.0.0.0", port=9000, log_level="info")
