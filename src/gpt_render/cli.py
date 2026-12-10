"""Command-line interface."""
import argparse
import json
import subprocess
import sys
from pathlib import Path

from .config import ProjectConfigError, load_project
from .engines.registry import build_registry
from .timeline import TimelineValidationError, validate_timeline
from .timeline_render import render_timeline


def main():
    parser = argparse.ArgumentParser(prog="gpt-render", description="RIKYPEE animation render orchestrator")
    sub = parser.add_subparsers(dest="command", required=True)
    validate_cmd = sub.add_parser("validate")
    validate_cmd.add_argument("project")
    timeline_cmd = sub.add_parser("timeline-validate", help="Validate a v0.4 shared shot timeline")
    timeline_cmd.add_argument("project")
    timeline_render_cmd = sub.add_parser("timeline-render", help="Render a v0.4 multi-shot Blender timeline")
    timeline_render_cmd.add_argument("project")
    timeline_render_cmd.add_argument("--output")
    render_cmd = sub.add_parser("render")
    render_cmd.add_argument("project")
    render_cmd.add_argument("--output")
    sub.add_parser("engines")
    args = parser.parse_args()
    registry = build_registry()
    try:
        if args.command == "engines":
            for name, adapter in registry.items():
                status = adapter.inspect()
                print(f"{name:14} {'AVAILABLE' if status.available else 'NOT DETECTED'}" +
                      (f" — {status.executable}" if status.executable else ""))
            return 0
        if args.command == "timeline-validate":
            project = json.loads(Path(args.project).read_text(encoding="utf-8"))
            print(json.dumps(validate_timeline(project), indent=2))
            return 0
        if args.command == "timeline-render":
            project = json.loads(Path(args.project).read_text(encoding="utf-8"))
            report = validate_timeline(project)
            output = args.output or project.get("output", "output/RIKYPEE-MASTER.mp4")
            rendered = render_timeline(args.project, output)
            print(json.dumps({**report, "rendered": str(rendered)}, indent=2))
            return 0
        project = load_project(args.project)
        if args.command == "validate":
            print(json.dumps({"valid": True, "project_name": project["project_name"],
                              "engine": project["engine"],
                              "estimate": registry[project["engine"]].estimate(project)}, indent=2))
            return 0
        output = args.output or project["output"]
        registry[project["engine"]].render(project, output)
        print(f"Render complete: {output}")
        return 0
    except (ProjectConfigError, TimelineValidationError, RuntimeError, OSError,
            ValueError, subprocess.CalledProcessError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
