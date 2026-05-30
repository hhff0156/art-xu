"""comfyui-mcp · FastAPI HTTP MCP server.

Architecture
------------
Claudian (Mac) → HTTP POST /mcp (JSON-RPC 2.0, Bearer auth)
              → this server (on 3090 core machine)
              → dispatches to ComfyUI workers (5+1)
              → uploads results to Tencent COS
              → returns COS URLs

This server is stateless w.r.t. the vault — Claudian passes all needed
context (prompt, LoRA URLs, ControlNet image URLs, ...) in each call.

Protocol
--------
Implements MCP 2024-11-05 over HTTP (JSON-RPC 2.0).
Endpoints:
  POST /mcp           — main JSON-RPC endpoint
  GET  /health        — liveness probe
  GET  /workers       — debug view of worker pool

Tools exposed
-------------
  generate_image  — SDXL / FLUX inference with LoRA + ControlNet + IP-Adapter
  train_lora      — kick off LoRA training on core machine (long-running)
  queue_status    — show worker pool state
"""
from __future__ import annotations

import json
import logging
import os
import uuid
from pathlib import Path
from typing import Any

import yaml
from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.responses import JSONResponse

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

app = FastAPI(title="comfyui-mcp", version="0.1.0")

# ---------- tool schemas ----------

TOOLS = [
    {
        "name": "generate_image",
        "description": (
            "Generate images via local ComfyUI cluster (5×SDXL workers + 1×3090 core for FLUX). "
            "Supports SDXL/FLUX with LoRA stacks, ControlNet (depth/canny/pose/lineart), "
            "and IP-Adapter. Returns Tencent COS URLs of the generated images."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "prompt": {"type": "string", "description": "Positive prompt. Include LoRA trigger words."},
                "negative_prompt": {"type": "string", "default": ""},
                "width": {"type": "integer", "default": 1024},
                "height": {"type": "integer", "default": 1024},
                "lora_urls": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "COS URLs of LoRA safetensors files to load (in order).",
                    "default": [],
                },
                "lora_strengths": {
                    "type": "array",
                    "items": {"type": "number"},
                    "description": "Strength for each LoRA (default 1.0 each).",
                    "default": [],
                },
                "controlnet": {
                    "type": "array",
                    "description": "ControlNet inputs.",
                    "items": {
                        "type": "object",
                        "properties": {
                            "type": {"type": "string", "enum": ["depth", "canny", "pose", "lineart", "tile"]},
                            "image_url": {"type": "string"},
                            "strength": {"type": "number", "default": 0.8},
                        },
                        "required": ["type", "image_url"],
                    },
                    "default": [],
                },
                "ip_adapter_image_url": {
                    "type": "string",
                    "description": "Optional reference image URL for IP-Adapter (style/character transfer).",
                },
                "model": {
                    "type": "string",
                    "enum": ["sdxl", "flux-q4", "flux-fp16"],
                    "default": "sdxl",
                    "description": "Pick base model. flux-fp16 forces routing to the 3090 core.",
                },
                "count": {"type": "integer", "default": 4, "description": "Batch size."},
                "seed": {"type": "integer", "default": -1, "description": "-1 = random."},
                "steps": {"type": "integer", "default": 25},
                "cfg": {"type": "number", "default": 7.0},
            },
            "required": ["prompt"],
        },
    },
    {
        "name": "train_lora",
        "description": (
            "Kick off a LoRA training job on the 3090 core machine. "
            "Long-running (30 min – 2 h). Returns a job_id; poll queue_status for progress."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "LoRA name; also used as filename and trigger."},
                "trigger_word": {"type": "string"},
                "reference_image_urls": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "10–30 training images, COS URLs.",
                },
                "base_model": {"type": "string", "enum": ["sdxl", "flux"], "default": "sdxl"},
                "rank": {"type": "integer", "default": 16},
                "steps": {"type": "integer", "default": 1500},
                "learning_rate": {"type": "number", "default": 1e-4},
            },
            "required": ["name", "trigger_word", "reference_image_urls"],
        },
    },
    {
        "name": "queue_status",
        "description": "Return current worker pool status: who is busy, who is idle, queued jobs.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]

# ---------- MCP protocol handlers ----------


def _ok(req_id: Any, result: dict) -> JSONResponse:
    return JSONResponse({"jsonrpc": "2.0", "id": req_id, "result": result})


def _err(req_id: Any, code: int, msg: str) -> JSONResponse:
    return JSONResponse({"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": msg}})


@app.post("/mcp")
async def mcp_endpoint(request: Request, authorization: str = Header(default="")):
    if authorization != f"Bearer {AUTH_TOKEN}":
        raise HTTPException(401, "Unauthorized")

    try:
        body = await request.json()
    except Exception as e:
        raise HTTPException(400, f"Invalid JSON: {e}")

    method = body.get("method")
    req_id = body.get("id")
    params = body.get("params", {}) or {}

    log.info("MCP request: method=%s id=%s", method, req_id)

    if method == "initialize":
        return _ok(req_id, {
            "protocolVersion": "2024-11-05",
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "comfyui-mcp", "version": "0.1.0"},
        })

    if method == "notifications/initialized":
        return JSONResponse({"jsonrpc": "2.0"}, status_code=204)

    if method == "tools/list":
        return _ok(req_id, {"tools": TOOLS})

    if method == "tools/call":
        tool_name = params.get("name")
        args = params.get("arguments", {}) or {}
        try:
            if tool_name == "generate_image":
                result = await handle_generate_image(args)
            elif tool_name == "train_lora":
                result = await handle_train_lora(args)
            elif tool_name == "queue_status":
                result = await handle_queue_status()
            else:
                return _err(req_id, -32601, f"Unknown tool: {tool_name}")
        except Exception as e:
            log.exception("Tool %s failed", tool_name)
            return _ok(req_id, {
                "content": [{"type": "text", "text": f"ERROR: {type(e).__name__}: {e}"}],
                "isError": True,
            })

        return _ok(req_id, {
            "content": [{"type": "text", "text": json.dumps(result, ensure_ascii=False, indent=2)}],
            "isError": False,
        })

    return _err(req_id, -32601, f"Unknown method: {method}")


@app.get("/health")
async def health():
    return {"status": "ok", "workers": len(worker_pool.workers)}


@app.get("/workers")
async def workers_debug():
    return worker_pool.status()


# ---------- tool implementations ----------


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


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("comfyui_mcp:app", host="0.0.0.0", port=9000, log_level="info")
