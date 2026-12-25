# Blender Unified Studio — Pipeline Reference

## FFmpeg Post-Processing Commands

### 1. Cinema Mode (Dual-Pass Anamorphic Bloom)
```bash
ffmpeg -y -i raw_render.mp4 -vf "split[a][b];[b]gblur=sigma=18,eq=brightness=0.05:saturation=1.2[bloom];[a][bloom]blend=all_mode=screen:all_opacity=0.35" -c:v libx264 -crf 18 -pix_fmt yuv420p cinema_final.mp4
```

### 2. Map & Clockwork Modes (High-Bitrate 1080p60 + Audio Mux)
```bash
ffmpeg -y -i raw_render.mp4 -i score.wav -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -c:a aac -b:a 320k -ar 48000 -shortest final_1080p60.mp4
```

## Environment Prerequisites (Antigravity Local / Sandbox)
- Blender 3.4+ (or 4.x with `BLENDER_EEVEE_NEXT`)
- FFmpeg 5.x+
- Python 3.10+ (optional: `geopandas`, `shapely`, `Pillow` for GeoJSON & title overlays)
