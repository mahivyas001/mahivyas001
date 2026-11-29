#!/usr/bin/env python3
"""
Pixel Art Portfolio Asset Capture Script
Uses Playwright (Headless Chromium) to capture screenshots and generate crisp pixel-art GIFs.
"""

import os
import sys
import time
import shutil
import subprocess
from playwright.sync_api import sync_playwright

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
TEMP_DIR = os.path.join(BASE_DIR, ".temp_capture")

os.makedirs(ASSETS_DIR, exist_ok=True)
os.makedirs(TEMP_DIR, exist_ok=True)

ROOM_FRAMES = os.path.join(TEMP_DIR, "room")
SIGNAL_FRAMES = os.path.join(TEMP_DIR, "signal")
os.makedirs(ROOM_FRAMES, exist_ok=True)
os.makedirs(SIGNAL_FRAMES, exist_ok=True)

TARGET_URL = os.environ.get("PORTFOLIO_URL", "https://mahivyas001.github.io/pixel-portfolio/")

def capture():
    print(f"Connecting to {TARGET_URL} (viewport: 1000x1600)...", flush=True)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(
            viewport={"width": 1000, "height": 1600},
            device_scale_factor=1
        )
        page = context.new_page()
        page.goto(TARGET_URL, wait_until="networkidle")
        # Ensure web fonts and API data have fully loaded
        page.wait_for_timeout(3000)

        # 1. Static Screenshots
        print("Capturing about.png...", flush=True)
        about_panel = page.locator(".about-panel")
        about_path = os.path.join(ASSETS_DIR, "about.png")
        about_panel.screenshot(path=about_path)

        print("Capturing projects.png...", flush=True)
        projects_section = page.locator(".projects-section")
        projects_path = os.path.join(ASSETS_DIR, "projects.png")
        projects_section.screenshot(path=projects_path)

        # Freeze unmanaged requestAnimationFrame to control animation frames deterministically
        page.evaluate("window.animate = () => {};")
        page.wait_for_timeout(200)

        # 2. Capture room.gif (6 seconds at 12 fps = 72 frames)
        print("Capturing 72 frames for room.gif...", flush=True)
        scene = page.locator(".scene")
        fps_room = 12
        duration_room = 6000 # ms
        total_room_frames = int(fps_room * (duration_room / 1000))
        for i in range(total_room_frames):
            t = i * (duration_room / total_room_frames)
            page.evaluate(f"window.drawScene({t});")
            frame_file = os.path.join(ROOM_FRAMES, f"frame_{i:03d}.png")
            scene.screenshot(path=frame_file)

        # 3. Capture signal-run.gif (one full runner loop = 15000 ms at 12 fps = 180 frames)
        fps_signal = 12
        duration_signal = 15000 # ms
        total_signal_frames = int(fps_signal * (duration_signal / 1000))
        print(f"Capturing {total_signal_frames} frames for signal-run.gif...", flush=True)
        run_panel = page.locator(".run-panel")
        for i in range(total_signal_frames):
            t = i * (duration_signal / total_signal_frames)
            page.evaluate(f"window.drawSignalRun({t});")
            frame_file = os.path.join(SIGNAL_FRAMES, f"frame_{i:03d}.png")
            run_panel.screenshot(path=frame_file)

        browser.close()

    print("Encoding room.gif with ffmpeg (nearest-neighbor palette)...", flush=True)
    room_gif = os.path.join(ASSETS_DIR, "room.gif")
    cmd_room = [
        "ffmpeg", "-y",
        "-framerate", str(fps_room),
        "-i", os.path.join(ROOM_FRAMES, "frame_%03d.png"),
        "-vf", "split[s0][s1];[s0]palettegen=max_colors=128:reserve_transparent=0[p];[s1][p]paletteuse=dither=none:diff_mode=rectangle",
        "-loop", "0",
        room_gif
    ]
    subprocess.run(cmd_room, check=True)

    print("Encoding signal-run.gif with ffmpeg (nearest-neighbor palette)...", flush=True)
    signal_gif = os.path.join(ASSETS_DIR, "signal-run.gif")
    cmd_signal = [
        "ffmpeg", "-y",
        "-framerate", str(fps_signal),
        "-i", os.path.join(SIGNAL_FRAMES, "frame_%03d.png"),
        "-vf", "split[s0][s1];[s0]palettegen=max_colors=64:reserve_transparent=0[p];[s1][p]paletteuse=dither=none:diff_mode=rectangle",
        "-loop", "0",
        signal_gif
    ]
    subprocess.run(cmd_signal, check=True)

    # Clean up temporary frames
    shutil.rmtree(TEMP_DIR, ignore_errors=True)

    def size_str(path):
        size = os.path.getsize(path)
        if size >= 1024 * 1024:
            return f"{size / (1024 * 1024):.2f} MB"
        return f"{size / 1024:.1f} KB"

    print("\n--- Portfolio Assets Generation Summary ---", flush=True)
    print(f"about.png:      {size_str(about_path)}", flush=True)
    print(f"projects.png:   {size_str(projects_path)}", flush=True)
    print(f"room.gif:       {size_str(room_gif)}", flush=True)
    print(f"signal-run.gif: {size_str(signal_gif)}", flush=True)

if __name__ == "__main__":
    capture()
