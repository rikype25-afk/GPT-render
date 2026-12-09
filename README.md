# RIKYPEE Animation Studio

A GitHub Actions-based animation production pipeline for original anime, 2D/3D animation, motion graphics, explainers, and cinematic video. The GitHub repository is the source of truth; Actions provides a reproducible CPU-first render runner.

## Seven-engine architecture

| Engine | Responsibility | Integration status |
|---|---|---|
| Blender | 3D scenes, character animation, lighting, rendering | **Working adapter + procedural demo** |
| Remotion | React-driven, frame-accurate video composition | **Working adapter + title demo** |
| FFmpeg | Encoding, compositing helpers, muxing and verification | **Working adapter** |
| Three.js | Browser-based 3D | Planned |
| Manim | Mathematical and educational animation | Planned |
| Python + OpenCV | Frame processing and visual QC | Planned |
| HTML + CSS + JavaScript | 2D motion graphics and browser animation | Planned |

The registry exposes all seven engine families. The first three now have rendering/encoding paths; the remaining four are explicitly marked as pending rather than being presented as production-ready.

## Quick start

Requirements: Python 3.11+, FFmpeg, plus Blender for Blender projects or Node.js 20+ for Remotion projects.

```bash
python -m pip install -e .
python -m gpt_render engines
python -m gpt_render validate projects/blender-demo.json
python -m gpt_render render projects/blender-demo.json
```

To render the Remotion sample:

```bash
python -m gpt_render validate projects/remotion-demo.json
python -m gpt_render render projects/remotion-demo.json
```

The Blender demo creates a procedural 3D scene and renders PNG frames before FFmpeg encodes MP4. The Remotion demo renders a deterministic React title composition. Neither sample uses AI image/video generation.

## GitHub Actions — Hybrid v0.3

Open **Actions → RIKYPEE Hybrid Render → Run workflow**. Select output resolution (720p–4K) and frame rate (30/60 FPS). The v0.3 hybrid workflow always executes all three engines in sequence:

1. Blender renders the procedural 3D segment.
2. Remotion renders the React-based motion/title segment.
3. FFmpeg renders a technical visual segment, then assembles all three clips into `RIKYPEE-HYBRID-MASTER.mp4`.

The artifact includes the final MP4, intermediate engine clips, FFprobe metadata, a contact sheet and a QC JSON report. The current demo concatenates three separate sample segments; it does **not yet** share a character asset package or a shot-level timeline across engines. Visual quality still requires human review. Standard GitHub-hosted runners are CPU-first; begin at 720p/1080p, as 4K can be resource- and time-intensive.

## Project manifests

Manifests live in `projects/`. They define engine, project-specific entrypoint, dimensions, frame rate, duration and output path. See the three demo manifests for examples.

## Quality gates

The pipeline is designed to enforce character/design continuity, valid frame count and dimensions, clean encoding, audio/video synchronization, readable typography, and visual inspection. Automated checks are diagnostic; they do not guarantee that every creative defect or AI artifact is eliminated.

## Repository layout

```text
.github/workflows/render.yml
docs/ARCHITECTURE.md
engines/
  blender/demo_scene.py
  remotion-template/
    package.json
    src/
projects/
src/gpt_render/
  cli.py
  config.py
  engines/
    blender.py
    remotion.py
    ffmpeg.py
scripts/blender_render.py
tests/
```

## Roadmap

1. **v0.1 Foundation:** schema, CLI, engine registry, FFmpeg smoke render.
2. **v0.2 Engine Integration:** Blender and Remotion render adapters and GitHub Actions setup.
3. **v0.3 Hybrid orchestration:** Blender + Remotion + FFmpeg run in one sequential pipeline with a single master MP4 and technical QC artifacts.
4. **v0.4 Remaining engines:** Three.js, Manim, OpenCV and HTML/CSS/JavaScript adapters.
4. Timeline and asset manager: shots, scenes, characters, reusable assets.
5. Continuity and QC reports with evidence, contact sheets and bounded repair passes.
6. Optional AI providers for image/video/voice generation. No paid provider or API key is assumed by default.

## Important limitations

GitHub Actions is an orchestrator and render runner, not a generative AI model. It can render procedural scenes and assets supplied to the repository. Text-to-image, text-to-video, character generation, voice generation, or automatic storyboarding require separately integrated model providers and may need credentials, credits, licensing review, and explicit approval. Standard hosted runners are not assumed to have a GPU.

Never commit API keys, access tokens, private source assets, or personal data.
