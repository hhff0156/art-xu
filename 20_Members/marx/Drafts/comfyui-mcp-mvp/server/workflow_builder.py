"""workflow_builder.py — Construct ComfyUI API-format workflow JSON dynamically.

ComfyUI's API workflow format is a dict of node-id → {class_type, inputs}.
Connections are encoded as inputs that reference other nodes by [node_id, output_index].

We build two flavors:
  - build_sdxl_workflow: SDXL + LoRA stack + ControlNet + IP-Adapter
  - build_flux_workflow: FLUX.1 dev (fp16 or GGUF Q4) + LoRA stack + ControlNet

Workflow nodes are assigned monotonic string IDs ("1", "2", ...).

This is an MVP: it builds the most common shape. For more elaborate workflows
(regional prompting, FaceID, multi-pass refinement) you should design in the
ComfyUI GUI, export the API JSON, save under server/workflows/, and load
that as a template (a "load + patch params" path is left as TODO).
"""
from __future__ import annotations

import random
from typing import Optional


# --------- defaults ---------
SDXL_CHECKPOINT = "sd_xl_base_1.0.safetensors"
SDXL_VAE = "sdxl_vae.safetensors"  # optional separate VAE
FLUX_CHECKPOINT_FP16 = "flux1-dev.safetensors"
FLUX_CHECKPOINT_Q4 = "flux1-dev-Q4_K_S.gguf"
FLUX_CLIP_L = "clip_l.safetensors"
FLUX_T5 = "t5xxl_fp8_e4m3fn.safetensors"
FLUX_VAE = "ae.safetensors"

CONTROLNET_MODELS = {
    "depth":   "control-lora-depth-rank256.safetensors",
    "canny":   "control-lora-canny-rank256.safetensors",
    "pose":    "control-lora-openpose-rank256.safetensors",
    "lineart": "control-lora-lineart-rank256.safetensors",
    "tile":    "control-lora-tile-rank256.safetensors",
}


def _next_id(state: dict) -> str:
    state["counter"] += 1
    return str(state["counter"])


def build_sdxl_workflow(
    prompt: str,
    negative: str,
    width: int,
    height: int,
    lora_names: list[str],
    lora_strengths: list[float],
    controlnet: list[dict],
    ip_adapter_image: Optional[str],
    count: int,
    seed: int,
    steps: int,
    cfg: float,
) -> dict:
    """Build SDXL workflow with optional LoRA stack, ControlNet, IP-Adapter."""
    state = {"counter": 0}
    wf: dict = {}

    # 1. Checkpoint
    ckpt_id = _next_id(state)
    wf[ckpt_id] = {
        "class_type": "CheckpointLoaderSimple",
        "inputs": {"ckpt_name": SDXL_CHECKPOINT},
    }

    # 2. LoRA stack — chain LoraLoader nodes
    model_ref = [ckpt_id, 0]  # MODEL output
    clip_ref = [ckpt_id, 1]   # CLIP output
    for lora_name, strength in zip(lora_names, lora_strengths):
        lid = _next_id(state)
        wf[lid] = {
            "class_type": "LoraLoader",
            "inputs": {
                "lora_name": lora_name,
                "strength_model": float(strength),
                "strength_clip": float(strength),
                "model": model_ref,
                "clip": clip_ref,
            },
        }
        model_ref = [lid, 0]
        clip_ref = [lid, 1]

    # 3. Text encoders
    pos_id = _next_id(state)
    wf[pos_id] = {
        "class_type": "CLIPTextEncode",
        "inputs": {"text": prompt, "clip": clip_ref},
    }
    neg_id = _next_id(state)
    wf[neg_id] = {
        "class_type": "CLIPTextEncode",
        "inputs": {"text": negative, "clip": clip_ref},
    }

    # 4. Empty latent
    latent_id = _next_id(state)
    wf[latent_id] = {
        "class_type": "EmptyLatentImage",
        "inputs": {"width": width, "height": height, "batch_size": count},
    }

    # 5. ControlNet chain — each CN node modifies positive conditioning
    pos_cond_ref = [pos_id, 0]
    neg_cond_ref = [neg_id, 0]
    for cn in controlnet:
        cn_loader_id = _next_id(state)
        wf[cn_loader_id] = {
            "class_type": "ControlNetLoader",
            "inputs": {"control_net_name": CONTROLNET_MODELS[cn["type"]]},
        }
        cn_img_id = _next_id(state)
        wf[cn_img_id] = {
            "class_type": "LoadImage",
            "inputs": {"image": cn["image"]},
        }
        cn_apply_id = _next_id(state)
        wf[cn_apply_id] = {
            "class_type": "ControlNetApplyAdvanced",
            "inputs": {
                "positive": pos_cond_ref,
                "negative": neg_cond_ref,
                "control_net": [cn_loader_id, 0],
                "image": [cn_img_id, 0],
                "strength": float(cn["strength"]),
                "start_percent": 0.0,
                "end_percent": 1.0,
            },
        }
        pos_cond_ref = [cn_apply_id, 0]
        neg_cond_ref = [cn_apply_id, 1]

    # 6. IP-Adapter (single image, simple stack)
    if ip_adapter_image:
        # IPAdapterUnifiedLoader + IPAdapterAdvanced (from ComfyUI_IPAdapter_plus)
        ipa_loader_id = _next_id(state)
        wf[ipa_loader_id] = {
            "class_type": "IPAdapterUnifiedLoader",
            "inputs": {"model": model_ref, "preset": "STANDARD (medium strength)"},
        }
        ipa_img_id = _next_id(state)
        wf[ipa_img_id] = {
            "class_type": "LoadImage",
            "inputs": {"image": ip_adapter_image},
        }
        ipa_apply_id = _next_id(state)
        wf[ipa_apply_id] = {
            "class_type": "IPAdapterAdvanced",
            "inputs": {
                "model": [ipa_loader_id, 0],
                "ipadapter": [ipa_loader_id, 1],
                "image": [ipa_img_id, 0],
                "weight": 0.7,
                "weight_type": "linear",
                "start_at": 0.0,
                "end_at": 1.0,
            },
        }
        model_ref = [ipa_apply_id, 0]

    # 7. KSampler
    if seed < 0:
        seed = random.randint(0, 2**31 - 1)
    ks_id = _next_id(state)
    wf[ks_id] = {
        "class_type": "KSampler",
        "inputs": {
            "seed": seed,
            "steps": steps,
            "cfg": cfg,
            "sampler_name": "dpmpp_2m",
            "scheduler": "karras",
            "denoise": 1.0,
            "model": model_ref,
            "positive": pos_cond_ref,
            "negative": neg_cond_ref,
            "latent_image": [latent_id, 0],
        },
    }

    # 8. VAE Decode
    vae_dec_id = _next_id(state)
    wf[vae_dec_id] = {
        "class_type": "VAEDecode",
        "inputs": {"samples": [ks_id, 0], "vae": [ckpt_id, 2]},
    }

    # 9. SaveImage
    save_id = _next_id(state)
    wf[save_id] = {
        "class_type": "SaveImage",
        "inputs": {"filename_prefix": "comfyui-mcp/sdxl", "images": [vae_dec_id, 0]},
    }

    return wf


def build_flux_workflow(
    prompt: str,
    negative: str,
    width: int,
    height: int,
    lora_names: list[str],
    lora_strengths: list[float],
    controlnet: list[dict],
    count: int,
    seed: int,
    steps: int,
    cfg: float,
    quantized: bool,
) -> dict:
    """Build FLUX.1 workflow. FLUX uses CFG=1.0 normally and doesn't really use
    negative prompt; we still wire it for completeness."""
    state = {"counter": 0}
    wf: dict = {}

    # 1. UNet loader (or GGUF for quantized)
    if quantized:
        unet_id = _next_id(state)
        wf[unet_id] = {
            "class_type": "UnetLoaderGGUF",  # ComfyUI-GGUF custom node
            "inputs": {"unet_name": FLUX_CHECKPOINT_Q4},
        }
    else:
        unet_id = _next_id(state)
        wf[unet_id] = {
            "class_type": "UNETLoader",
            "inputs": {"unet_name": FLUX_CHECKPOINT_FP16, "weight_dtype": "default"},
        }

    # 2. Dual CLIP loader (FLUX uses CLIP-L + T5)
    clip_id = _next_id(state)
    wf[clip_id] = {
        "class_type": "DualCLIPLoader",
        "inputs": {
            "clip_name1": FLUX_T5,
            "clip_name2": FLUX_CLIP_L,
            "type": "flux",
        },
    }

    # 3. VAE
    vae_id = _next_id(state)
    wf[vae_id] = {
        "class_type": "VAELoader",
        "inputs": {"vae_name": FLUX_VAE},
    }

    # 4. LoRA stack
    model_ref = [unet_id, 0]
    clip_ref = [clip_id, 0]
    for lora_name, strength in zip(lora_names, lora_strengths):
        lid = _next_id(state)
        wf[lid] = {
            "class_type": "LoraLoader",
            "inputs": {
                "lora_name": lora_name,
                "strength_model": float(strength),
                "strength_clip": float(strength),
                "model": model_ref,
                "clip": clip_ref,
            },
        }
        model_ref = [lid, 0]
        clip_ref = [lid, 1]

    # 5. Text encoders
    pos_id = _next_id(state)
    wf[pos_id] = {
        "class_type": "CLIPTextEncode",
        "inputs": {"text": prompt, "clip": clip_ref},
    }
    neg_id = _next_id(state)
    wf[neg_id] = {
        "class_type": "CLIPTextEncode",
        "inputs": {"text": negative, "clip": clip_ref},
    }

    # 6. Empty latent (FLUX uses 16 channel latent via EmptySD3LatentImage)
    latent_id = _next_id(state)
    wf[latent_id] = {
        "class_type": "EmptySD3LatentImage",
        "inputs": {"width": width, "height": height, "batch_size": count},
    }

    # 7. ControlNet (FLUX uses xlabs FluxControlNet — class name may vary by version)
    pos_cond_ref = [pos_id, 0]
    neg_cond_ref = [neg_id, 0]
    for cn in controlnet:
        cn_loader_id = _next_id(state)
        wf[cn_loader_id] = {
            "class_type": "ControlNetLoader",
            "inputs": {"control_net_name": f"flux-{cn['type']}-controlnet.safetensors"},
        }
        cn_img_id = _next_id(state)
        wf[cn_img_id] = {
            "class_type": "LoadImage",
            "inputs": {"image": cn["image"]},
        }
        cn_apply_id = _next_id(state)
        wf[cn_apply_id] = {
            "class_type": "ControlNetApplyAdvanced",
            "inputs": {
                "positive": pos_cond_ref,
                "negative": neg_cond_ref,
                "control_net": [cn_loader_id, 0],
                "image": [cn_img_id, 0],
                "strength": float(cn["strength"]),
                "start_percent": 0.0,
                "end_percent": 1.0,
            },
        }
        pos_cond_ref = [cn_apply_id, 0]
        neg_cond_ref = [cn_apply_id, 1]

    # 8. KSampler (FLUX prefers euler + simple)
    if seed < 0:
        seed = random.randint(0, 2**31 - 1)
    ks_id = _next_id(state)
    wf[ks_id] = {
        "class_type": "KSampler",
        "inputs": {
            "seed": seed,
            "steps": steps,
            "cfg": cfg,  # 1.0 for FLUX dev
            "sampler_name": "euler",
            "scheduler": "simple",
            "denoise": 1.0,
            "model": model_ref,
            "positive": pos_cond_ref,
            "negative": neg_cond_ref,
            "latent_image": [latent_id, 0],
        },
    }

    # 9. VAE Decode
    vae_dec_id = _next_id(state)
    wf[vae_dec_id] = {
        "class_type": "VAEDecode",
        "inputs": {"samples": [ks_id, 0], "vae": [vae_id, 0]},
    }

    # 10. SaveImage
    save_id = _next_id(state)
    wf[save_id] = {
        "class_type": "SaveImage",
        "inputs": {
            "filename_prefix": f"comfyui-mcp/flux-{'q4' if quantized else 'fp16'}",
            "images": [vae_dec_id, 0],
        },
    }

    return wf
