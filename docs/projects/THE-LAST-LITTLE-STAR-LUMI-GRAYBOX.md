# Lumi Gray-Box Blockout — Blender

This is the first procedural 3D proportion prototype for CHAR-LUMI-001.

## Run locally or on a Blender-enabled runner

```bash
blender -b --python engines/blender/lumi_graybox.py
```

The script writes:
- `output/lumi-graybox-v1.0.png` — single-frame review render.
- `output/lumi-graybox-v1.0.blend` — editable Blender scene.

## What this prototype establishes

- Compact pear-shaped torso and oversized head silhouette.
- Medium rounded leaf-like ears.
- Short curled tail.
- Large amber eyes with layered iris, pupil, and catchlights.
- Short limbs, muzzle, belly patch, and centered golden chest star.
- Simple studio camera and lighting for a first proportion review.

## Explicit limitations

This is a gray-box/procedural blockout made from primitive forms. It is **not** the final character mesh, sculpt, groomed fur, production material, facial rig, body rig, or animation-ready asset. It has not yet been rendered or visually approved on the target GitHub Actions runner.

## Acceptance checks before advancing

1. Confirm silhouette and proportions against the approved Lumi reference.
2. Inspect front, three-quarter, side, and rear views.
3. Adjust ear/tail scale and eye placement if needed.
4. Replace primitive forms with a coherent production mesh.
5. Add a tested rig only after the base model is approved.
6. Benchmark a representative render before scheduling any long film render.

Do not run the 60-second film render from this prototype.
