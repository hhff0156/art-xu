"""Entry point for comfyui-mcp.

Usage
-----
  cd server/
  python -m venv .venv
  # Linux/Mac:
  source .venv/bin/activate
  # Windows:
  .venv\\Scripts\\activate

  pip install -r requirements.txt
  cp config.example.yaml config.yaml
  # edit config.yaml (auth.token, cos.*, workers[*].ip)

  python run.py
  # → listens on 0.0.0.0:9000
"""
import os
import sys
from pathlib import Path

HERE = Path(__file__).parent
os.chdir(HERE)
sys.path.insert(0, str(HERE))

import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "comfyui_mcp:app",
        host=os.environ.get("COMFYUI_MCP_HOST", "0.0.0.0"),
        port=int(os.environ.get("COMFYUI_MCP_PORT", "9000")),
        log_level="info",
        reload=False,
    )
