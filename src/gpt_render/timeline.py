"""Validation helpers for the v0.4 shared shot timeline."""
from __future__ import annotations

from typing import Any


class TimelineValidationError(ValueError):
    """Raised when a production timeline is incomplete or inconsistent."""


SUPPORTED_ENGINES = {"blender", "remotion", "ffmpeg", "threejs", "manim", "opencv", "web-animation"}


def validate_timeline(project: dict[str, Any]) -> dict[str, Any]:
    """Validate ordered, contiguous frame ranges and continuity references.

    Frame ranges are inclusive. This validates structure, not artistic quality.
    """
    timeline = project.get("timeline")
    if not isinstance(timeline, dict) or timeline.get("timebase") != "frames":
        raise TimelineValidationError("timeline.timebase must be 'frames'")
    shots = timeline.get("shots")
    if not isinstance(shots, list) or not shots:
        raise TimelineValidationError("timeline.shots must be a non-empty list")

    brief = project.get("brief", {})
    fps, duration = brief.get("fps"), brief.get("duration_seconds")
    if not isinstance(fps, int) or fps <= 0 or not isinstance(duration, (int, float)) or duration <= 0:
        raise TimelineValidationError("brief.fps and brief.duration_seconds must be positive")
    expected_frames = round(fps * duration)

    seen: set[str] = set()
    expected_start = 0
    engines: set[str] = set()
    for index, shot in enumerate(shots, start=1):
        if not isinstance(shot, dict):
            raise TimelineValidationError(f"shot {index} must be an object")
        shot_id = shot.get("shot_id")
        if not isinstance(shot_id, str) or not shot_id.strip() or shot_id in seen:
            raise TimelineValidationError(f"shot {index} has a missing or duplicate shot_id")
        start, end = shot.get("start_frame"), shot.get("end_frame")
        if not isinstance(start, int) or not isinstance(end, int) or start < 0 or end < start:
            raise TimelineValidationError(f"{shot_id} has an invalid inclusive frame range")
        if start != expected_start:
            raise TimelineValidationError(f"{shot_id} starts at frame {start}; expected {expected_start} (gap/overlap)")
        engine = shot.get("engine")
        if engine not in SUPPORTED_ENGINES:
            raise TimelineValidationError(f"{shot_id} has unsupported engine '{engine}'")
        for field in ("purpose", "subject", "action", "framing", "camera", "lighting"):
            if not isinstance(shot.get(field), str) or not shot[field].strip():
                raise TimelineValidationError(f"{shot_id} requires non-empty '{field}'")
        refs = shot.get("continuity_refs", [])
        if not isinstance(refs, list) or any(ref not in seen for ref in refs):
            raise TimelineValidationError(f"{shot_id} continuity_refs must refer only to earlier shots")
        seen.add(shot_id)
        engines.add(engine)
        expected_start = end + 1

    if expected_start != expected_frames:
        raise TimelineValidationError(
            f"Timeline covers {expected_start} frames; expected {expected_frames} from duration × FPS"
        )
    return {
        "valid": True,
        "shot_count": len(shots),
        "frame_count": expected_frames,
        "duration_seconds": duration,
        "engines_routed": sorted(engines),
        "quality_profile": project.get("quality_profile", "unspecified"),
    }
