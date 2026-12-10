import json
from pathlib import Path

import pytest

from gpt_render.timeline import TimelineValidationError, validate_timeline


TEMPLATE = json.loads(Path("projects/v0.4-production-template.json").read_text())


def test_v04_template_has_contiguous_master_timeline():
    result = validate_timeline(TEMPLATE)
    assert result["valid"] is True
    assert result["shot_count"] == 3
    assert result["frame_count"] == 900
    assert result["engines_routed"] == ["blender", "remotion"]


def test_rejects_gap_or_overlap():
    project = json.loads(json.dumps(TEMPLATE))
    project["timeline"]["shots"][1]["start_frame"] = 91
    with pytest.raises(TimelineValidationError, match="gap/overlap"):
        validate_timeline(project)


def test_rejects_unknown_continuity_reference():
    project = json.loads(json.dumps(TEMPLATE))
    project["timeline"]["shots"][1]["continuity_refs"] = ["MISSING"]
    with pytest.raises(TimelineValidationError, match="continuity_refs"):
        validate_timeline(project)


def test_rejects_incomplete_timeline_duration():
    project = json.loads(json.dumps(TEMPLATE))
    project["timeline"]["shots"][-1]["end_frame"] = 898
    with pytest.raises(TimelineValidationError, match="covers"):
        validate_timeline(project)
