# RIKYPEE Animation Studio

A GitHub Actions-based animation production pipeline for anime, 2D/3D animation, motion graphics, explainers, and cinematic video. This repository is the source of truth; GitHub Actions provides the render runner.

## Seven-engine architecture

| Engine | Responsibility |
|---|---|
| Blender | 3D scenes, character animation, lighting, rendering |
| Remotion | React-driven compositions and timeline-based video |
| FFmpeg | Editing, compositing, audio/video muxing, encoding, delivery QC |
| Three.js | Real-time and web-based 3D scenes |
| Manim | Mathematical, scientific, and educational animation |
| Python + OpenCV | Frame processing, visual effects, image/video inspection |
| HTML + CSS + JavaScript | 2D motion graphics, titles, browser-based animation |

All seven are supported engine targets. A project installs and runs only the engines it needs; FFmpeg is the standard final encode/QC stage.

## Current implementation status

**Foundation / MVP scaffold.** The project schema, engine registry, CLI validation, FFmpeg test-render path, and manual GitHub Actions workflow are being established. Engine-specific production adapters and full end-to-end creative rendering are incremental milestones—not claimed as complete by this scaffold.

## Quick start

Requirements: Python 3.11+, FFmpeg on PATH.

```bash
python -m pip install -e .
python -m gpt_render validate projects/demo.json
python -m gpt_render engines
python -m gpt_render render projects/demo.json --output output/demo.mp4
```

The demo render creates a silent technical test clip. It validates the runner and encoding pipeline; it is not an AI-generated anime episode.

## GitHub Actions

Open **Actions → GPT Render → Run workflow**. Choose a project JSON path and output resolution. The workflow installs FFmpeg, validates the project, renders the current FFmpeg MVP, and uploads the MP4 as an artifact.

For 4K, start with a short test render and check runtime/storage limits before rendering a full-length project. GitHub-hosted runners are CPU-based by default; GPU rendering is not assumed.

## Project manifest

See [projects/demo.json](projects/demo.json). A project declares its engine, resolution, frame rate, duration, output, and creative brief.

## Quality gates

The production pipeline is intended to enforce:
- Character and design continuity across shots.
- Timeline, frame-rate, aspect-ratio, and resolution consistency.
- No unintended flicker, warped anatomy, duplicate limbs, broken typography, or abrupt transitions.
- Audio/video synchronization and clean encoding.
- Rights-aware use of source assets, models, fonts, music, and voice.
- Human review for creative approval before publishing.

Automated checks can detect technical defects and some visual anomalies, but cannot guarantee every frame is aesthetically perfect or completely free of AI artifacts.

## Repository layout

```text
.github/workflows/render.yml
docs/ARCHITECTURE.md
projects/demo.json
src/gpt_render/
  __main__.py
  cli.py
  config.py
  engines/
    base.py
    registry.py
    ffmpeg.py
tests/test_config.py
```

## Roadmap

1. Foundation: schema, CLI, engine registry, FFmpeg smoke render.
2. Engine adapters: Blender, Remotion, Three.js, Manim, OpenCV, Web Animation.
3. Timeline and asset manager: shots, scenes, characters, reusable assets.
4. Continuity and quality-control reports with repair suggestions.
5. Multi-stage render orchestration, caching, resumable jobs, artifact packaging.
6. Optional AI providers for image/video/voice generation. No paid provider or API key is assumed by default.

## Security

Never commit API keys, access tokens, private source assets, or personal data. Store secrets in GitHub Actions Secrets only when an external provider is deliberately connected.
