import pytest
from gpt_render.config import ProjectConfigError, validate_project

VALID = {"project_name": "test", "engine": "ffmpeg", "fps": 30,
         "duration_seconds": 5, "output": "output/test.mp4", "resolution": "1080p"}


def test_valid_project():
    validate_project(VALID)


def test_rejects_unknown_engine():
    with pytest.raises(ProjectConfigError):
        validate_project({**VALID, "engine": "unknown"})


def test_rejects_invalid_fps():
    with pytest.raises(ProjectConfigError):
        validate_project({**VALID, "fps": 0})


def test_rejects_invalid_resolution():
    with pytest.raises(ProjectConfigError):
        validate_project({**VALID, "resolution": "8k"})


def test_blender_requires_scene_or_blend_file():
    with pytest.raises(ProjectConfigError):
        validate_project({**VALID, "engine": "blender"})


def test_remotion_requires_project_directory():
    with pytest.raises(ProjectConfigError):
        validate_project({**VALID, "engine": "remotion"})
