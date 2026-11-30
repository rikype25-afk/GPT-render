# RIKYPEE Audio Pipeline

Post-render FFmpeg mixer. It leaves the Remotion animation engine and existing render path intact.

## Layers
- Voiceover: MP3/WAV; required for a final narrated episode.
- Voice source: uploaded recording or TTS-generated MP3/WAV. TTS generation is provider-neutral and happens before this mixer; no paid provider or API key is required here.
- Background music: optional, looped by default, fades, and sidechain ducking under narration.
- Sound effects: optional assets with exact start offsets in seconds.
- Final mix: AAC 48 kHz, loudness normalization and peak limiting. Video stream is copied without re-encoding.

## Episode configuration
Copy audio/episodes/episode-template.json to audio/episodes/<video-id>.json. Asset paths are relative to repository root.

    {
      "voiceover": {"file":"audio/assets/voiceover/narration.wav","required":true,"volume":1.0},
      "background_music": {"enabled":true,"file":"audio/assets/music/bed.mp3","loop":true,"volume":0.22,"ducking":true,"fade_in_seconds":1,"fade_out_seconds":2},
      "sound_effects": [{"file":"audio/assets/sfx/impact.wav","start_seconds":15.0,"volume":0.7}]
    }

## Test
    python scripts/audio/mix_audio.py --self-test

The test generates temporary synthetic audio/video, exercises all three layers, and verifies AAC at 48 kHz. It does not use real assets.

Use the same narration take for the existing word-level alignment tools and final mix to avoid drift. Missing required voiceover fails the mix instead of publishing music-only output. The original Remotion MP4 remains an intermediate; the mixed MP4 is the delivery candidate.
