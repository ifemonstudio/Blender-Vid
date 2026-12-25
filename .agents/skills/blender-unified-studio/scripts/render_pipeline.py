"""
Blender Unified Studio — Starter EEVEE Render Pipeline
Run via: blender --background --python scripts/render_pipeline.py -- --manifest manifest.json
"""
import sys
import json
import argparse
import bpy
from mathutils import Vector

def parse_args():
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]
    else:
        argv = []
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=str, required=True, help="Path to manifest.json")
    parser.add_argument("--output", type=str, default="raw_render.mp4", help="Output video path")
    return parser.parse_args(argv)

def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def configure_render(cfg, output_path):
    scene = bpy.context.scene
    scene.render.engine = cfg.get("render_engine", "BLENDER_EEVEE")
    scene.render.resolution_x, scene.render.resolution_y = cfg.get("resolution", [1920, 1080])
    scene.render.fps = cfg.get("fps", 60)
    scene.frame_start = 1
    scene.frame_end = int(cfg.get("duration_seconds", 10) * scene.render.fps)
    scene.render.image_settings.file_format = "FFMPEG"
    scene.render.ffmpeg.format = "MPEG4"
    scene.render.ffmpeg.codec = "H264"
    scene.render.filepath = output_path

def setup_camera_and_light(cfg):
    # Camera
    cam_data = bpy.data.cameras.new("MainCamera")
    cam_data.lens = cfg.get("camera", {}).get("focal_length_mm", 35)
    cam_obj = bpy.data.objects.new("MainCamera", cam_data)
    bpy.context.collection.objects.link(cam_obj)
    bpy.context.scene.camera = cam_obj

    # Target empty for Track-To constraint
    target = bpy.data.objects.new("CameraTarget", None)
    bpy.context.collection.objects.link(target)
    constraint = cam_obj.constraints.new(type="TRACK_TO")
    constraint.target = target
    constraint.track_axis = "TRACK_NEGATIVE_Z"
    constraint.up_axis = "UP_Y"

    for kf in cfg.get("camera", {}).get("keyframes", []):
        frame = kf["frame"]
        cam_obj.location = Vector(kf["location"])
        cam_obj.keyframe_insert(data_path="location", frame=frame)
        target.location = Vector(kf["target"])
        target.keyframe_insert(data_path="location", frame=frame)

    # Sun Light
    light_data = bpy.data.lights.new(name="KeySun", type="SUN")
    light_data.energy = 3.5
    light_obj = bpy.data.objects.new(name="KeySun", object_data=light_data)
    light_obj.rotation_euler = (0.9, 0.2, 0.7)
    bpy.context.collection.objects.link(light_obj)

def build_mode_geometry(mode):
    # Placeholder base geometry — Antigravity agent extends this per prompt
    if mode == "cinema":
        bpy.ops.mesh.primitive_torus_add(major_radius=3.0, minor_radius=0.15, location=(0, 0, 1))
        bpy.ops.mesh.primitive_cube_add(size=1.5, location=(0, 0, 1))
    elif mode == "map_diorama":
        bpy.ops.mesh.primitive_grid_add(x_subdivisions=32, y_subdivisions=32, size=12, location=(0, 0, 0))
    elif mode == "clockwork_map":
        bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=4.0, depth=0.3, location=(0, 0, 0))

def main():
    args = parse_args()
    with open(args.manifest, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    reset_scene()
    configure_render(cfg, args.output)
    setup_camera_and_light(cfg)
    build_mode_geometry(cfg.get("mode", "cinema"))
    bpy.ops.render.render(animation=True)

if __name__ == "__main__":
    main()
