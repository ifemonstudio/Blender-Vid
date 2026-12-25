---
name: blender-unified-studio
description: Unified 3D Blender EEVEE video production skill combining three modes: (1) Cinema Engine (sci-fi/abstract one-take 3D cinematics with anamorphic bloom), (2) Map-Based 3D Design (photorealistic OSM/GeoJSON city & country diorama flythroughs with PBR textures), and (3) Clockwork Relief Map (Game of Thrones-style unfolding 3D relief-map title sequences). Delivers 1080p MP4 videos with camera animation, lighting, titles, and audio.
---

# Blender Unified Studio

Use this skill to plan, build, render, and composite 1080p MP4 3D videos in Blender (EEVEE) across three specialized production modes.

## Mode Selection

Select the mode that best matches the user's request:

1. **Mode A — Cinema Engine (`cinema`)**
   - **Use for:** Sci-fi, abstract, monolith reveals, orbital armillary rings, Dyson/singularity scenes, or sleek one-take 3D camera flights.
   - **Specs:** 1920x1080, 30/60fps, EEVEE with bloom/glare, parameterized JSON manifest, dual-pass FFmpeg anamorphic bloom, and 48 kHz stereo score synced to the climax beat.

2. **Mode B — Map-Based 3D Design (`map_diorama`)**
   - **Use for:** Photorealistic historical city or country 3D map flythroughs, miniature diorama map animations, real-coordinate 3D relief maps.
   - **Specs:** 1920x1080, true 3D camera motion (zero still-picture slideshows), OpenStreetMap/GeoJSON coordinates, 2K weathered architectural PBR textures, rivers/street life, sculpted map borders, native-script titles (HarfBuzz/Pillow), and instrumental music.

3. **Mode C — Clockwork Relief Map (`clockwork_map`)**
   - **Use for:** *Game of Thrones*-style 3D clockwork relief-map title sequences, unfolding 3D landmarks on a map, golden-hour cartographic flythroughs.
   - **Specs:** Single continuous one-take 1920x1080 60fps high-bitrate MP4, real GPS GeoJSON country borders, mipmapped PBR textures, golden-hour raking lighting, animated gear/clockwork mechanisms, bilingual titles, and orchestral/Lyria-style score.

## Workflow

1. **Parse Intent & Pick Mode**: Determine whether the prompt fits `cinema`, `map_diorama`, or `clockwork_map`.
2. **Generate Scene Manifest**: Create a `manifest.json` matching `references/manifest-schema.json` with camera keyframes, geometry parameters, lighting preset, title overlays, and audio cues.
3. **Build & Render in Blender**: Run `blender --background --python scripts/render_pipeline.py -- --manifest manifest.json` to generate the 3D scene and render frames/video via EEVEE.
4. **Post-Processing & Audio Mix (FFmpeg)**:
   - Apply dual-pass anamorphic bloom (for `cinema`) or golden-hour color grading (for `clockwork_map`).
   - Composite titles and mux 48 kHz stereo audio.
   - Export final `output_1080p.mp4` (`libx264`, `-crf 18`, `-pix_fmt yuv420p`).
5. **Visual QA**: Extract 3 keyframe thumbnails (start, climax, end) and verify framing, lighting, and zero ghosting before delivering the final MP4.
