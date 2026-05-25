#!/usr/bin/env python3
"""Render a Gantt chart for a film project from a task list.

Usage:
    python render_gantt.py tasks.json
    python render_gantt.py tasks.csv --out-dir <dir> --basename <name>
    python render_gantt.py tasks.json --group-by owner --palette colorblind

Outputs <out-dir>/<basename>.html (interactive) and <out-dir>/<basename>.png (static).

By default <out-dir> resolves to <vault>/20_Members/{userName}/attachments/, where the
vault root is the nearest ancestor of this script that contains both .obsidian/ and
.claudian/, and userName is read from .claudian/claudian-settings.json.
"""

import argparse
import json
import re
import sys
from datetime import datetime, date
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


# Default phase colors for the team. Tasks with other phase names will go to "其他" (grey).
DEFAULT_PHASE_COLORS = {
    "开发": "#7B6CF6",
    "前期": "#4DABF7",
    "拍摄": "#F76707",
    "后期": "#37B24D",
    "宣发": "#F03E3E",
}
DEFAULT_OTHER_COLOR = "#868E96"

# This script lives at <skill>/scripts/render_gantt.py
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent


# --------------------------------------------------------------------------- helpers

def find_vault_root(start: Path) -> Path | None:
    """Walk up from `start`, look for a folder containing both .obsidian/ and .claudian/."""
    p = start.resolve()
    for _ in range(10):
        if (p / ".obsidian").is_dir() and (p / ".claudian").is_dir():
            return p
        if p.parent == p:
            break
        p = p.parent
    return None


def get_current_username(vault_root: Path) -> str:
    """Read userName from .claudian/claudian-settings.json. Fallback 'shared'."""
    settings = vault_root / ".claudian" / "claudian-settings.json"
    if settings.is_file():
        try:
            with open(settings, "r", encoding="utf-8") as f:
                return json.load(f).get("userName", "shared")
        except Exception:
            return "shared"
    return "shared"


def default_out_dir() -> Path:
    """Resolve `<vault>/20_Members/{user}/attachments/`. Fallback CWD if not in vault."""
    vault = find_vault_root(SCRIPT_DIR)
    if vault is None:
        return Path.cwd()
    user = get_current_username(vault)
    return vault / "20_Members" / user / "attachments"


# Tolerant date parser
_DATE_PATTERNS = [
    "%Y-%m-%d",
    "%Y/%m/%d",
    "%Y.%m.%d",
    "%Y年%m月%d日",
    "%Y年%m月%d",
]


def normalize_date(s: str) -> str:
    """Coerce various date formats into ISO YYYY-MM-DD. Raises ValueError if unparseable."""
    if not s:
        raise ValueError("empty date")
    s = s.strip()
    # Drop range-conjunctions like '2026年6月1日至7月15日' → take the left side
    s = re.split(r"[至到~—－-]\s*(?=\d{4}|[一二三四五六七八九十])", s)[0].strip()
    # Try our explicit patterns first
    for fmt in _DATE_PATTERNS:
        try:
            return datetime.strptime(s, fmt).date().isoformat()
        except ValueError:
            continue
    # Last resort: pandas (handles 2026-06, English month names, etc.)
    try:
        return pd.to_datetime(s).date().isoformat()
    except Exception as e:
        raise ValueError(f"cannot parse date: {s!r}") from e


def sanitize(name: str) -> str:
    """Replace filesystem-unsafe characters in project names."""
    cleaned = re.sub(r'[\\/:*?"<>|\s]+', "_", name).strip("_")
    return cleaned or "project"


# --------------------------------------------------------------------------- loading

def load_tasks(path: Path) -> dict:
    """Load tasks from JSON or CSV. Returns the canonical {project, tasks} dict."""
    if path.suffix.lower() == ".json":
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    elif path.suffix.lower() in (".csv", ".tsv"):
        sep = "," if path.suffix.lower() == ".csv" else "\t"
        df = pd.read_csv(path, sep=sep, dtype=str).fillna("")
        if "depends_on" in df.columns:
            df["depends_on"] = df["depends_on"].apply(
                lambda s: [x.strip() for x in str(s).split(";") if x.strip()]
            )
        else:
            df["depends_on"] = [[] for _ in range(len(df))]
        if "is_milestone" in df.columns:
            df["is_milestone"] = df["is_milestone"].str.lower().isin(
                ["true", "1", "yes", "y", "是"]
            )
        else:
            df["is_milestone"] = False
        tasks = df.to_dict(orient="records")
        data = {"project": path.stem, "tasks": tasks}
    else:
        raise ValueError(f"Unsupported file type: {path.suffix}")

    # Normalize dates
    for t in data.get("tasks", []):
        for key in ("start", "end"):
            if key in t and t[key]:
                t[key] = normalize_date(str(t[key]))
    return data


def load_palette(name: str) -> tuple[dict, str]:
    """Return (phase_colors, other_color). Falls back to default with a warning."""
    if name == "default":
        return DEFAULT_PHASE_COLORS, DEFAULT_OTHER_COLOR
    palette_path = SKILL_DIR / "assets" / f"{name}_palette.json"
    if not palette_path.is_file():
        print(f"⚠ palette '{name}' not found at {palette_path}; using default",
              file=sys.stderr)
        return DEFAULT_PHASE_COLORS, DEFAULT_OTHER_COLOR
    with open(palette_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["phase_colors"], data.get("other_color", DEFAULT_OTHER_COLOR)


# --------------------------------------------------------------------------- rendering

def sort_tasks(tasks: list, group_by: str, phase_order: list) -> list:
    """Sort tasks for stable, readable vertical ordering."""
    full_order = phase_order + ["其他"]

    def phase_key(t):
        p = t.get("phase", "其他")
        return full_order.index(p) if p in full_order else len(full_order)

    if group_by == "owner":
        return sorted(tasks, key=lambda t: (t.get("owner", ""), t.get("start", "")))
    return sorted(tasks, key=lambda t: (phase_key(t), t.get("start", "")))


def build_figure(data: dict, group_by: str, palette_name: str,
                 week_or_month: str) -> go.Figure:
    project = data.get("project", "项目")
    phase_colors, other_color = load_palette(palette_name)
    tasks = sort_tasks(data["tasks"], group_by, list(phase_colors.keys()))

    regular = [t for t in tasks if not t.get("is_milestone")]
    milestones = [t for t in tasks if t.get("is_milestone")]

    df = pd.DataFrame([{
        "Task": f"{t.get('owner', '')} · {t['name']}",
        "Start": t["start"],
        "End": t["end"],
        "Phase": t.get("phase") if t.get("phase") in phase_colors else "其他",
        "Owner": t.get("owner", ""),
        "Name": t["name"],
    } for t in regular])

    color_map = {**phase_colors, "其他": other_color}

    fig = px.timeline(
        df, x_start="Start", x_end="End", y="Task",
        color="Phase", color_discrete_map=color_map,
        category_orders={"Phase": list(color_map.keys())},
        hover_data={"Owner": True, "Name": True, "Start": True, "End": True,
                    "Task": False, "Phase": True},
        title=f"{project} — 项目横道图",
    )
    fig.update_yaxes(autorange="reversed")

    if milestones:
        fig.add_trace(go.Scatter(
            x=[m["start"] for m in milestones],
            y=[f"★ {m['name']}" for m in milestones],
            mode="markers+text",
            marker=dict(symbol="diamond", size=18, color="#212529",
                        line=dict(width=1, color="white")),
            text=[m["name"] for m in milestones],
            textposition="middle right",
            textfont=dict(size=11, color="#212529"),
            showlegend=False,
            hovertemplate="<b>%{text}</b><br>%{x|%Y-%m-%d}<extra>里程碑</extra>",
        ))

    # Time axis granularity
    if week_or_month == "auto":
        if regular:
            total_span_days = (
                datetime.fromisoformat(max(t["end"] for t in regular))
                - datetime.fromisoformat(min(t["start"] for t in regular))
            ).days
            dtick = "M1" if total_span_days > 180 else 7 * 24 * 3600 * 1000
        else:
            dtick = "M1"
    elif week_or_month == "month":
        dtick = "M1"
    else:  # 'week'
        dtick = 7 * 24 * 3600 * 1000
    fig.update_xaxes(dtick=dtick)

    fig.update_layout(
        height=max(400, 32 * (len(regular) + len(milestones)) + 200),
        font=dict(family="PingFang SC, Microsoft YaHei, Arial, sans-serif", size=12),
        plot_bgcolor="white",
        legend=dict(orientation="h", y=-0.12, title=""),
        margin=dict(l=20, r=20, t=60, b=40),
    )
    fig.update_xaxes(gridcolor="#E9ECEF", showgrid=True)
    fig.update_yaxes(gridcolor="#F1F3F5")

    return fig


# --------------------------------------------------------------------------- main

def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("tasks", help="Path to tasks file (JSON or CSV)")
    parser.add_argument("--out-dir", default=None,
                        help="Output directory; defaults to <vault>/20_Members/{user}/attachments")
    parser.add_argument("--basename", default=None,
                        help="Output filename prefix; defaults to gantt-<project>-<YYYYMMDD>")
    parser.add_argument("--group-by", choices=["phase", "owner"], default="phase",
                        help="Vertical ordering of tasks")
    parser.add_argument("--palette", default="default",
                        help="Color palette: 'default', 'colorblind', or any "
                             "<name>_palette.json file in assets/")
    parser.add_argument("--week-or-month", choices=["auto", "week", "month"],
                        default="auto", help="Time axis granularity")
    args = parser.parse_args()

    data = load_tasks(Path(args.tasks))
    fig = build_figure(data, args.group_by, args.palette, args.week_or_month)

    out_dir = Path(args.out_dir) if args.out_dir else default_out_dir()
    out_dir.mkdir(parents=True, exist_ok=True)

    project_name = sanitize(data.get("project", "project"))
    basename = args.basename or f"gantt-{project_name}-{date.today():%Y%m%d}"

    html_path = out_dir / f"{basename}.html"
    png_path = out_dir / f"{basename}.png"

    fig.write_html(str(html_path), include_plotlyjs="cdn")
    print(f"✓ HTML written: {html_path}")

    try:
        fig.write_image(str(png_path), width=1600, scale=2)
        print(f"✓ PNG  written: {png_path}")
    except Exception as e:
        print(f"⚠ PNG export skipped — install kaleido for PNG output:")
        print(f"     pip install kaleido")
        print(f"   underlying error: {e}")


if __name__ == "__main__":
    main()
