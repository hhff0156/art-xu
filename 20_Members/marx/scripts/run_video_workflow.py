#!/usr/bin/env python3
"""Drive the video-studio canvas workflow headless — the LibTV-style Agent API.

An external agent (OpenClaw / cron / you) POSTs a node-workflow to the local
video-studio server; it runs prompt→image→video server-side and returns the COS
URLs. Honors the server's daily budget cap ($100/day by default).

Usage:
  python run_video_workflow.py --demo                 # built-in prompt→image→video
  python run_video_workflow.py path/to/workflow.json  # your own graph

workflow.json shape (either {"workflow": {...}} or just {nodes, edges}):
  {
    "nodes": [
      {"id":"p1","variant":"prompt","prompt":"..."},
      {"id":"img","variant":"t2i","params":{"size":"1536x1024"}},
      {"id":"vid","variant":"i2v","prompt":"motion...","params":{"duration":5,"resolution":"720p","ratio":"16:9"}}
    ],
    "edges": [{"source":"p1","target":"img"},{"source":"img","target":"vid"}]
  }
variant ∈ prompt | t2i(GPT-image-2) | i2v(Seedance, chains off an upstream image
or falls back to text→video) | veo(Veo 3.1). Cross-platform: Python 3 stdlib only.
"""
import argparse
import json
import sys
import urllib.request

ENDPOINT = "http://localhost:3020/api/canvas/run"

DEMO = {
    "source": "openclaw",
    "workflow": {
        "nodes": [
            {"id": "p1", "variant": "prompt", "prompt": "赛博朋克雨夜，霓虹倒映在积水路面，低角度电影感推镜，35mm"},
            {"id": "img", "variant": "t2i", "params": {"size": "1536x1024"}},
            {"id": "vid", "variant": "i2v", "prompt": "缓慢推近，雨丝飘落", "params": {"duration": 5, "resolution": "720p", "ratio": "16:9"}},
        ],
        "edges": [
            {"source": "p1", "target": "img"},
            {"source": "img", "target": "vid"},
        ],
    },
}


def run(payload, endpoint=ENDPOINT, timeout=600):
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(endpoint, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def main():
    ap = argparse.ArgumentParser(description="Run a video-studio canvas workflow headless.")
    ap.add_argument("workflow", nargs="?", help="path to a workflow JSON file")
    ap.add_argument("--demo", action="store_true", help="run the built-in prompt→image→video demo")
    ap.add_argument("--endpoint", default=ENDPOINT)
    a = ap.parse_args()

    if a.demo:
        payload = DEMO
    elif a.workflow:
        with open(a.workflow, encoding="utf-8") as f:
            payload = json.load(f)
        if "workflow" not in payload:
            payload = {"source": "openclaw", "workflow": payload}
    else:
        ap.error("give a workflow JSON path or --demo")

    try:
        res = run(payload, a.endpoint)
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code}: {e.read().decode('utf-8', 'replace')}", file=sys.stderr)
        sys.exit(2)

    for r in res.get("results", []):
        print(f"  {r['nodeId']:>6}  {r['kind']:<5}  {r.get('model', '')}: {r['url']}")
    b = res.get("budget", {})
    print(f"今日预算: ${b.get('spentUsd', 0):.2f} / ${b.get('capUsd', 0):.2f}  (余 ${b.get('capUsd',0)-b.get('spentUsd',0):.2f})")
    if res.get("stoppedReason"):
        print("停止原因:", res["stoppedReason"], file=sys.stderr)
    sys.exit(0 if res.get("ok") else 1)


if __name__ == "__main__":
    main()
