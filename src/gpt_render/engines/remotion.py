"""Remotion adapter for deterministic React composition rendering."""
import shutil
import subprocess
from pathlib import Path

from .base import EngineAdapter


class RemotionAdapter(EngineAdapter):
    name = "remotion"
    executable_names = ("node",)

    def validate(self, project):
        if not shutil.which("node") or not shutil.which("npm"):
            raise RuntimeError("Both Node.js and npm are required for Remotion rendering.")
        project_dir = Path(project["project_dir"])
        if not project_dir.is_dir():
            raise RuntimeError(f"Remotion project directory not found: {project_dir}")
        if not (project_dir / "package.json").is_file():
            raise RuntimeError(f"Remotion package.json not found in {project_dir}")
        if not (project_dir / "src" / "index.ts").is_file():
            raise RuntimeError(f"Remotion entrypoint src/index.ts not found in {project_dir}")

    def estimate(self, project):
        result = super().estimate(project)
        result["pipeline"] = "Remotion React composition → MP4/H.264"
        result["frames"] = round(project["duration_seconds"] * project["fps"])
        return result

    def render(self, project, output):
        self.validate(project)
        project_dir = Path(project["project_dir"]).resolve()
        target = Path(output).resolve()
        target.parent.mkdir(parents=True, exist_ok=True)
        if not (project_dir / "node_modules").is_dir():
            subprocess.run(["npm", "install", "--no-audit", "--no-fund"], cwd=project_dir, check=True)
        frames = round(float(project["duration_seconds"]) * int(project["fps"]))
        command = [
            "npx", "--no-install", "remotion", "render",
            "src/index.ts", "RikypeeDemo", str(target),
            "--codec=h264",
            f"--width={project.get('width', 1920)}",
            f"--height={project.get('height', 1080)}",
            f"--fps={project['fps']}",
            f"--duration={frames}",
            "--concurrency=2",
        ]
        subprocess.run(command, cwd=project_dir, check=True)
        if not target.is_file() or target.stat().st_size == 0:
            raise RuntimeError("Remotion completed without producing an MP4.")
        return target
