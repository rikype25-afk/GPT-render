# GPT-render — RIKYPEE Animated Shorts

This branch prepares GitHub Actions rendering for the Animated Shorts Kit.

## One-time source upload required

Upload the supplied `GPT-render-install-bundle.zip` to the repository root using **Add file → Upload files** on branch `install/animated-shorts-kit`. Keep the filename exact.

The bundle contains the existing Remotion + React Three Fiber engine, character/environment libraries, Claude skill, references, and the original local render command. It is kept as a ZIP because this GitHub integration cannot transfer the binary archive directly.

## Run a render

1. Upload `GPT-render-install-bundle.zip` to this branch.
2. Open **Actions → Render Animated Short → Run workflow**.
3. Choose a story folder, lighting tier, and output size.
4. Download the MP4 from the run's **Artifacts** section.

| Setting | Dimensions | Composition |
|---|---:|---|
| Preview | 540 × 960 | Preview |
| Full HD | 1080 × 1920 | Video |

The workflow is manually triggered and does not modify `main`.
