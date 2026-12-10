# RIKYPEE Animation Studio

A GitHub Actions-based animation production pipeline for original anime, 2D/3D animation, motion graphics, explainers, and cinematic video. The GitHub repository is the source of truth; Actions provides a reproducible CPU-first render runner.

## v0.4 direction — All production / Maximum Quality

The studio supports all production families while routing each project only to the engines that contribute to it. "All" does not mean every engine runs in every render. The maximum-quality standard prioritizes story, shot continuity, intentional camera/motion, visual inspection, audio integrity and technical QC. A successful encode alone is not approval.

See [v0.4 Maximum Quality Production Standard](docs/V0.4-MAXIMUM-QUALITY-SPEC.md) and the [v0.4 multi-shot project template](projects/v0.4-production-template.json).

Validate a shared shot timeline:

```bash
python -m gpt_render timeline-validate projects/v0.4-production-template.json
```

## Seven-engine architecture

| Engine | Responsibility | Integration status |
|---|---|---|
| Blender | 3D scenes, character animation, lighting, rendering | **Working adapter + procedural demo** |
| Remotion | React-driven, frame-accurate video composition | **Working adapter + title demo** |
| FFmpeg | Encoding, compositing helpers, muxing and verification | **Working adapter** |
| Three.js | Browser-based 3D | Planned |
| Manim | Mathematical and educational animation | Planned |
| Python + OpenCV | Frame processing and visual QC | QC dependency optional; full adapter pending |
| HTML + CSS + JavaScript | 2D motion graphics and browser animation | Planned |

The registry exposes all seven engine families. Only Blender, Remotion and FFmpeg currently have render paths. Runtime detection is not proof of a production adapter.

## Quick start

Requirements: Python 3.11+, FFmpeg, plus Blender for Blender projects or Node.js 20+ for Remotion projects.

```bash
python -m pip install -e .
python -m gpt_render engines
python -m gpt_render validate projects/blender-demo.json
python -m gpt_render render projects/blender-demo.json
```

## GitHub Actions — Hybrid v0.3 baseline

Open **Actions → RIKYPEE Hybrid Render → Run workflow**. Select output resolution and frame rate. The existing baseline runs Blender, Remotion and FFmpeg samples and publishes the final MP4 as a standalone asset in a GitHub Release. It still represents a technical smoke pipeline: its three sample segments are not yet a shared story or common shot timeline.

## v0.4 implementation status

- [x] Define all-production / maximum-quality standard.
- [x] Add shared frame-based shot timeline template.
- [x] Add deterministic timeline validation and tests.
- [ ] Render a coherent multi-shot production from shared continuity assets.
- [ ] Route shots into a common master timeline instead of concatenating unrelated demos.
- [ ] Add evidence-backed visual QC and human review record.
- [ ] Prove each remaining engine with an actual runner render before marking it operational.

## Maximum-quality gates

Story/editorial, character and environment continuity, visual integrity, intentional motion, audio integrity, and technical validation are separate gates. Automated image metrics are diagnostics; visual review is required. Critical failures block approval.

## Important limitations

GitHub Actions is an orchestrator and render runner, not a generative AI model. It can render procedural scenes and assets supplied to the repository. Text-to-image, text-to-video, character generation, voice generation, or automatic storyboarding require separately integrated model providers and may need credentials, credits, licensing review and explicit approval. Standard hosted runners are CPU-first; 4K/60 FPS must be tested with a representative sample.

Never commit API keys, access tokens, private source assets, or personal data.
