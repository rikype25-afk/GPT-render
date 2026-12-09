# Architecture

## Execution model
GitHub Actions checks out the selected revision, installs Python and FFmpeg, reads the project manifest, installs only the selected engine runtime, renders, verifies the MP4 with ffprobe, and uploads it as an artifact.

## Engine adapter contract
Adapters implement:
- `validate(project)`: check runtime and required project inputs.
- `estimate(project)`: report frame count and pipeline description.
- `render(project, output)`: render to the requested output path.
- `inspect()`: report whether the runtime executable is available.

The next contract expansion will add structured render manifests, checksums, and engine-specific QC.

## Implemented engines

### Blender
The Blender adapter runs in background mode. A project may provide a procedural `scene_script` or an existing `.blend` file. The script writes numbered PNG frames; FFmpeg encodes the sequence into H.264 MP4. The included `projects/blender-demo.json` creates a simple animated 3D RIKYPEE title scene. CPU rendering is the baseline.

### Remotion
The Remotion adapter uses a project directory containing a pinned `package.json` and `src/index.ts`. It installs npm dependencies when needed and runs the Remotion CLI with an explicit composition ID, dimensions, frame rate, duration and output path. The included template demonstrates deterministic frame-based React motion.

### FFmpeg
FFmpeg provides the technical smoke-render path and encodes Blender PNG sequences to MP4. It is the standard final container/codec validation layer.

## Pending engines
Three.js, Manim, Python/OpenCV, and HTML/CSS/JavaScript are registered as engine families, but their production adapters are not yet implemented. The CLI must report this limitation instead of silently routing them to another engine.

## Workflow
The manual GitHub Actions workflow accepts a project manifest and output resolution. It derives the engine from the manifest, conditionally installs Blender or Node.js, runs the adapter, checks the output with ffprobe, and uploads the MP4. It does not yet dispatch a workflow automatically from the ChatGPT conversation.

## Quality-control stages
1. Manifest and asset validation.
2. Engine render and expected frame-count checks.
3. MP4 existence and stream metadata verification.
4. Future additions: black/freeze/flicker detection, contact sheets, continuity inspection and visual repair reports.
5. Human creative review before publication.

Automated QC is a guardrail, not a guarantee of aesthetic quality or perfect artifact removal.

## AI generation boundary
GitHub Actions can render procedural scenes and supplied assets. It cannot independently generate high-quality images, video, characters, dialogue, or voice from a text prompt without a separate model/provider integration. Such integrations may require secrets, credits and licensing review; none are configured by default.
