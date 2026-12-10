import json
from pathlib import Path

import pytest

from gpt_render.timeline_render import render_timeline


def test_timeline_renderer_rejects_non_blender_shot_before_launch(tmp_path, monkeypatch):
    project = json.loads(Path("projects/v0.4-production-template.json").read_text())
    project["timeline"]["shots"][1]["engine"] = "remotion"
    manifest = tmp_path / "project.json"
    manifest.write_text(json.dumps(project))

    def unexpected_call(*args, **kwargs):
        pytest.fail("Renderer must reject unsupported engines before launching Blender or FFmpeg")

    monkeypatch.setattr("gpt_render.timeline_render.shutil.which", unexpected_call)
    monkeypatch.setattr("gpt_render.timeline_render.subprocess.run", unexpected_call)

    with pytest.raises(RuntimeError, match="currently supports Blender shots only"):
        render_timeline(str(manifest), str(tmp_path / "out.mp4"))
