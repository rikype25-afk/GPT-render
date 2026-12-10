# RIKYPEE Multi-Engine Rendering v0.3

## Accepted operating decision

- Production mode: **Hybrid**
- Engine policy: **All**
- Required engines on every hybrid run: **Blender, Remotion, FFmpeg**
- Default output: MP4 / H.264
- User-selectable output: 720p, 1080p, 1440p, 4K; 30 or 60 fps

## Execution contract

1. Validate all three source manifests.
2. Apply one shared output resolution and frame-rate profile to runtime copies.
3. Render Blender 3D sample segment.
4. Render Remotion composition segment.
5. Render FFmpeg technical segment.
6. Normalize dimensions, frame rate, sample aspect ratio and timestamps.
7. Concatenate segments in the fixed order Blender → Remotion → FFmpeg.
8. Verify the final MP4 with FFprobe and create a contact sheet and machine-readable QC report.
9. Upload final video, intermediate clips and QC evidence as a GitHub Actions artifact.

## Current implementation boundary

This v0.3 workflow proves that all three adapters can be orchestrated in one GitHub Actions job and that their outputs can be assembled into one MP4. The three demo clips are independent sequential segments. They do not yet exchange character models, scene assets, animation state, camera metadata, or a shared shot timeline. This is a hybrid render pipeline, not yet a unified cross-engine scene graph.

The FFmpeg demo segment is a generated technical color-field clip, not a full editorial scene. The final assembly currently removes audio (-an); shared audio, dialogue, music and SFX routing are planned for the next integration stage.

## Quality and operational constraints

- technical_status: PASS means the MP4 exists and basic stream/dimension checks passed. It does not mean artistic review passed.
- visual_review: NOT_PERFORMED is intentionally explicit. Review the uploaded contact sheet and full MP4.
- GitHub-hosted runners are CPU-first. 4K/60 FPS may exceed practical time, memory or disk budgets.
- The workflow does not call any image, video or voice generation provider. No paid AI API, GPU runner or external storage is assumed.
- No render is considered delivered until a real workflow run succeeds and its artifact is confirmed.

## Next engineering milestone

Build a shared project/timeline schema with shot IDs, asset references, frame ranges, camera and continuity metadata; add explicit adapters that consume and emit this schema; then use FFmpeg as the final compositor/muxer with audio support. Add per-engine smoke tests and a bounded QC/re-render loop before describing the pipeline as production-ready.
