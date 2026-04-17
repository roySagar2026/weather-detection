#!/usr/bin/env python3
# ============================================================
# download_assets.py — One-Time Asset Downloader
# ============================================================
# Run this script ONCE after setting up your virtual environment
# to download the background images used by the app.
#
# Usage:
#     python download_assets.py
#
# Images are saved to:  weather_app/assets/images/
# ============================================================

import os
import urllib.request
import sys

# ── Background image URLs (free-to-use from Unsplash) ────────
IMAGES = {
    "clear.jpg":        "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=1280&q=80",
    "clouds.jpg":       "https://images.unsplash.com/photo-1534088568595-a066f410bcda?w=1280&q=80",
    "rain.jpg":         "https://images.unsplash.com/photo-1519692933481-e162a57d6721?w=1280&q=80",
    "snow.jpg":         "https://images.unsplash.com/photo-1547754980-3df97fed72a8?w=1280&q=80",
    "thunderstorm.jpg": "https://images.unsplash.com/photo-1605727216801-e27ce1d0cc28?w=1280&q=80",
    "mist.jpg":         "https://images.unsplash.com/photo-1485236715568-ddc5ee6ca227?w=1280&q=80",
    "default.jpg":      "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=1280&q=80",
}

def download_images():
    # Resolve path to assets/images/ relative to this script
    script_dir  = os.path.dirname(os.path.abspath(__file__))
    images_dir  = os.path.join(script_dir, "assets", "images")
    os.makedirs(images_dir, exist_ok=True)

    print("Downloading background images…\n")

    for filename, url in IMAGES.items():
        dest = os.path.join(images_dir, filename)

        if os.path.isfile(dest):
            print(f"  ✓  {filename}  (already exists, skipped)")
            continue

        try:
            print(f"  ↓  Downloading {filename}…", end=" ", flush=True)
            # Add a browser-like User-Agent so Unsplash doesn't block the request
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as resp, \
                 open(dest, "wb") as f:
                f.write(resp.read())
            print("done ✓")
        except Exception as exc:
            print(f"FAILED ✗  ({exc})")
            print(f"     → Please download '{filename}' manually from:\n"
                  f"       {url}\n"
                  f"       and save it to:  assets/images/{filename}\n")

    print("\nAll done!  You can now run:  python main.py")

if __name__ == "__main__":
    download_images()
