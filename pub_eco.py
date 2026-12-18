#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Publish an item into the economy shelf (data_eco.json) of the computer site."""
import json, os, sys, subprocess, shutil, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data_eco.json")

item_id, title, summary, src, dur_s, date_label = sys.argv[1:7]
dur_s = float(dur_s)

data = json.load(open(DATA, encoding="utf-8")) if os.path.exists(DATA) else {"items": []}
assert item_id not in [i["id"] for i in data["items"]], f"{item_id} already published"

os.makedirs(os.path.join(ROOT, "videos"), exist_ok=True)
os.makedirs(os.path.join(ROOT, "posters"), exist_ok=True)
dst_video = os.path.join(ROOT, "videos", item_id + ".mp4")
shutil.copyfile(src, dst_video)

size = os.path.getsize(dst_video)
size_label = f"{size/1048576:.1f} ميجا"
m, s = divmod(int(round(dur_s)), 60)
duration = f"{m}:{s:02d}"

# poster at 1/3 of the video
poster_t = max(60, int(dur_s) // 3)
poster = os.path.join(ROOT, "posters", item_id + ".jpg")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(poster_t), "-i", dst_video,
                "-frames:v", "1", "-q:v", "3", poster], check=True)

data["items"].append({
    "id": item_id, "title": title, "summary": summary, "duration": duration,
    "date_label": date_label, "size_label": size_label, "dims": "1280×720",
})
json.dump(data, open(DATA, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
subprocess.run([sys.executable, os.path.join(ROOT, "gen.py")], check=True)
print(f"{item_id} published {size/1048576:.1f}MB {duration}")
