"""install_comfyui.py — One-shot setup for a ComfyUI worker (5060Ti or 3090).

Runs on each of your 5+1 worker machines. Cross-platform (Windows/Linux/Mac),
Python 3.10+ only (no shell commands except git/pip via subprocess).

What it does
------------
1. Clone ComfyUI into ./ComfyUI/
2. Create a venv and install PyTorch + ComfyUI deps (CUDA 12.4 build by default)
3. Clone required custom nodes (from required_custom_nodes.txt)
4. Download recommended base models if --download-models is passed
   (SDXL base, SDXL VAE, FLUX dev fp16 / GGUF Q4, ControlNet LoRAs)
5. Start a tiny sidecar HTTP server (comfyui-mcp-agent) on :8189 that:
     - downloads LoRA/image from COS URL when MCP asks
     - puts them in the right ComfyUI subdir (models/loras, input)
   This avoids needing SMB/NFS file shares between workers.

Usage
-----
  python install_comfyui.py --root C:\\comfyui-worker --role sdxl
  python install_comfyui.py --root /opt/comfyui-worker --role core --download-models

Roles control which models get downloaded:
  sdxl, sdxl-cn, sdxl-ip  → SDXL base, VAE, ControlNet, IP-Adapter
  flux-q4                 → FLUX GGUF Q4
  core                    → SDXL base + FLUX fp16 + training deps (kohya_ss)
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import urllib.request
import venv
from pathlib import Path

# ---- model download manifest ----

DOWNLOADS = {
    "sdxl-base": (
        "https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/resolve/main/sd_xl_base_1.0.safetensors",
        "models/checkpoints/sd_xl_base_1.0.safetensors",
        7_105_348_000,
    ),
    "sdxl-vae": (
        "https://huggingface.co/madebyollin/sdxl-vae-fp16-fix/resolve/main/sdxl_vae.safetensors",
        "models/vae/sdxl_vae.safetensors",
        334_643_000,
    ),
    "flux-q4": (
        "https://huggingface.co/city96/FLUX.1-dev-gguf/resolve/main/flux1-dev-Q4_K_S.gguf",
        "models/unet/flux1-dev-Q4_K_S.gguf",
        6_811_000_000,
    ),
    "flux-fp16": (
        # gated — user must have HF token + accepted license; placeholder URL.
        "https://huggingface.co/black-forest-labs/FLUX.1-dev/resolve/main/flux1-dev.safetensors",
        "models/unet/flux1-dev.safetensors",
        23_802_000_000,
    ),
    "flux-clip-l": (
        "https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/clip_l.safetensors",
        "models/clip/clip_l.safetensors",
        246_000_000,
    ),
    "flux-t5": (
        "https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/t5xxl_fp8_e4m3fn.safetensors",
        "models/clip/t5xxl_fp8_e4m3fn.safetensors",
        4_900_000_000,
    ),
    "flux-vae": (
        "https://huggingface.co/black-forest-labs/FLUX.1-schnell/resolve/main/ae.safetensors",
        "models/vae/ae.safetensors",
        335_000_000,
    ),
}

ROLE_MODELS = {
    "sdxl":     ["sdxl-base", "sdxl-vae"],
    "sdxl-cn":  ["sdxl-base", "sdxl-vae"],
    "sdxl-ip":  ["sdxl-base", "sdxl-vae"],
    "flux-q4":  ["flux-q4", "flux-clip-l", "flux-t5", "flux-vae"],
    "core":     ["sdxl-base", "sdxl-vae", "flux-fp16", "flux-clip-l", "flux-t5", "flux-vae"],
}

CUSTOM_NODES = [
    "https://github.com/ltdrdata/ComfyUI-Manager.git",
    "https://github.com/cubiq/ComfyUI_IPAdapter_plus.git",
    "https://github.com/Fannovel16/comfyui_controlnet_aux.git",
    "https://github.com/city96/ComfyUI-GGUF.git",
    "https://github.com/cubiq/PuLID_ComfyUI.git",
    "https://github.com/kijai/ComfyUI-KJNodes.git",
]


def run(cmd: list[str], cwd: Path | None = None, env: dict | None = None) -> None:
    print(f"  $ {' '.join(cmd)}")
    subprocess.run(cmd, cwd=cwd, env=env, check=True)


def step(msg: str) -> None:
    print(f"\n=== {msg} ===")


def venv_python(venv_dir: Path) -> Path:
    if os.name == "nt":
        return venv_dir / "Scripts" / "python.exe"
    return venv_dir / "bin" / "python"


def clone_comfyui(root: Path) -> Path:
    step("Clone ComfyUI")
    comfy = root / "ComfyUI"
    if not comfy.exists():
        run(["git", "clone", "https://github.com/comfyanonymous/ComfyUI.git", str(comfy)])
    else:
        run(["git", "-C", str(comfy), "pull"])
    return comfy


def setup_venv(comfy: Path) -> Path:
    step("Create venv + install deps")
    venv_dir = comfy / ".venv"
    if not venv_dir.exists():
        venv.create(venv_dir, with_pip=True)
    py = venv_python(venv_dir)
    run([str(py), "-m", "pip", "install", "--upgrade", "pip"])
    # PyTorch with CUDA 12.4 (适配 5060 Ti Blackwell 与 3090 Ampere)
    run([str(py), "-m", "pip", "install",
         "torch", "torchvision", "torchaudio",
         "--index-url", "https://download.pytorch.org/whl/cu124"])
    # ComfyUI requirements
    run([str(py), "-m", "pip", "install", "-r", str(comfy / "requirements.txt")])
    # Our sidecar deps
    run([str(py), "-m", "pip", "install", "fastapi", "uvicorn[standard]", "httpx", "aiofiles"])
    return py


def install_custom_nodes(comfy: Path) -> None:
    step("Install custom nodes")
    nodes_dir = comfy / "custom_nodes"
    nodes_dir.mkdir(exist_ok=True)
    for repo in CUSTOM_NODES:
        name = repo.rstrip("/").split("/")[-1].removesuffix(".git")
        dest = nodes_dir / name
        if dest.exists():
            print(f"  - {name} already present, skipping")
            continue
        run(["git", "clone", repo, str(dest)])


def download_models(comfy: Path, role: str) -> None:
    step(f"Download base models for role={role}")
    keys = ROLE_MODELS.get(role, [])
    if not keys:
        print(f"  no model manifest for role={role}, skipping")
        return
    for key in keys:
        url, rel, expected_size = DOWNLOADS[key]
        target = comfy / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            print(f"  - {rel} exists, skipping")
            continue
        print(f"  downloading {url}")
        print(f"  → {target}  (~{expected_size//1_000_000} MB)")
        urllib.request.urlretrieve(url, target)


def write_sidecar(comfy: Path) -> None:
    step("Install comfyui-mcp-agent sidecar (port 8189)")
    sidecar = comfy / "mcp_agent.py"
    sidecar.write_text(
        '''"""comfyui-mcp-agent — tiny HTTP service on :8189 that lets the
central comfyui-mcp dispatch assets (LoRA, ControlNet ref images) onto this
worker without needing SMB/NFS shared storage."""
import hashlib
import os
import urllib.parse
import urllib.request
from pathlib import Path
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

COMFY_ROOT = Path(__file__).parent
SUBDIR_MAP = {
    "loras": COMFY_ROOT / "models" / "loras",
    "input": COMFY_ROOT / "input",
    "controlnet": COMFY_ROOT / "models" / "controlnet",
    "ipadapter": COMFY_ROOT / "models" / "ipadapter",
}

app = FastAPI(title="comfyui-mcp-agent")

class EnsureReq(BaseModel):
    url: str
    subdir: str
    filename: str

@app.post("/ensure_asset")
def ensure_asset(req: EnsureReq):
    target_dir = SUBDIR_MAP.get(req.subdir)
    if target_dir is None:
        raise HTTPException(400, f"Unknown subdir: {req.subdir}")
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / req.filename
    if not target.exists():
        urllib.request.urlretrieve(req.url, target)
    return {"filename": req.filename, "size": target.stat().st_size}

@app.get("/health")
def health():
    return {"status": "ok", "comfy_root": str(COMFY_ROOT)}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8189)
''',
        encoding="utf-8",
    )
    print(f"  wrote {sidecar}")


def write_start_scripts(comfy: Path) -> None:
    step("Write start scripts")
    py = venv_python(comfy / ".venv")

    # Windows .bat
    bat = comfy.parent / "start_worker.bat"
    bat.write_text(
        f'@echo off\r\n'
        f'start "ComfyUI" "{py}" "{comfy / "main.py"}" --listen 0.0.0.0 --port 8188\r\n'
        f'start "MCP-Agent" "{py}" "{comfy / "mcp_agent.py"}"\r\n',
        encoding="utf-8",
    )
    print(f"  wrote {bat}")

    # Linux/Mac .sh
    sh = comfy.parent / "start_worker.sh"
    sh.write_text(
        f"#!/usr/bin/env bash\n"
        f"set -e\n"
        f'"{py}" "{comfy / "main.py"}" --listen 0.0.0.0 --port 8188 &\n'
        f'"{py}" "{comfy / "mcp_agent.py"}" &\n'
        f"wait\n",
        encoding="utf-8",
    )
    sh.chmod(0o755)
    print(f"  wrote {sh}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, help="Install root dir, e.g. C:\\comfyui-worker")
    ap.add_argument("--role", required=True,
                    choices=["sdxl", "sdxl-cn", "sdxl-ip", "flux-q4", "core"])
    ap.add_argument("--download-models", action="store_true",
                    help="Also download recommended base models (slow, lots of disk).")
    args = ap.parse_args()

    root = Path(args.root).expanduser().resolve()
    root.mkdir(parents=True, exist_ok=True)

    comfy = clone_comfyui(root)
    setup_venv(comfy)
    install_custom_nodes(comfy)
    if args.download_models:
        download_models(comfy, args.role)
    write_sidecar(comfy)
    write_start_scripts(comfy)

    print("\n✅ Done. Next:")
    print(f"   1. cd {root}")
    print("   2. Start the worker:")
    if os.name == "nt":
        print("      .\\start_worker.bat")
    else:
        print("      ./start_worker.sh")
    print("   3. Check from MCP host:")
    print("      curl http://<this-machine-ip>:8188/queue")
    print("      curl http://<this-machine-ip>:8189/health")


if __name__ == "__main__":
    main()
