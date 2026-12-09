# Architecture

## Execution model
GitHub Actions checks out the selected revision, installs only the runtime required by the selected project, validates the manifest, executes an engine adapter, and stores render outputs as workflow artifacts.

## Adapter contract
Every production adapter will expose `validate(project)`, `estimate(project)`, `render(project, output)`, `inspect()`, and a render manifest containing engine version, settings, inputs, and output checksum.

## Engine routing
- 3D character animation: Blender → FFmpeg.
- React/timeline composition: Remotion → FFmpeg.
- Browser 3D: Three.js/Web Animation → browser capture → FFmpeg.
- Mathematical explainers: Manim → FFmpeg.
- Frame-level processing and QC: Python + OpenCV → FFmpeg.
- Mixed productions: scene-specific adapters → FFmpeg final assembly.

## Current status
The registry probes all seven engine families. FFmpeg has the first deterministic smoke-render implementation. The other engine entries are runtime probes, not complete production adapters yet.

## Quality-control stages
1. Manifest and asset validation.
2. Character/style/shot continuity checks.
3. Render completion and frame-count verification.
4. Black-frame, freeze, flicker, and dimension checks.
5. Audio stream and synchronization checks when enabled.
6. Encode/container verification.
7. Human creative review before publication.

Automated QC is a guardrail, not a guarantee of aesthetic quality or perfect artifact removal.
