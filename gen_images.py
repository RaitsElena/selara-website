#!/usr/bin/env python3
"""Generate section images for Selara Plastic website via kie.ai"""
import requests, time, os, sys

API_KEY = "893ba0674cc590133d98622b72a8319d"
BASE    = "https://api.kie.ai/api/v1/jobs"
HEADERS = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
OUT_DIR = "/home/lena/selara-website/public"

JOBS = [
    {
        "file": "hero-portrait.webp",
        "aspect_ratio": "2:3",
        "prompt": (
            "Editorial fashion photography. Elegant woman, 30s, standing gracefully, "
            "natural radiant skin, serene confident expression. Wearing a soft silk ivory dress. "
            "Background: warm ivory gradient #F6F3F0, minimal studio. Full body or 3/4 shot. "
            "Soft natural light from side window. Professional retouching — natural, not overdone. "
            "Premium luxury aesthetic. No text. No logos."
        ),
    },
    {
        "file": "card-face.webp",
        "aspect_ratio": "3:4",
        "prompt": (
            "Editorial close-up portrait. Beautiful woman, 32, after facial rejuvenation. "
            "Perfect refined skin, elegant cheekbones, lifted natural look. "
            "Warm ivory background. Soft diffused studio light. "
            "Cinematic color grade — warm tones #F6F3F0. No text."
        ),
    },
    {
        "file": "card-bust.webp",
        "aspect_ratio": "3:4",
        "prompt": (
            "Editorial fashion photography. Woman, 28, elegant pose, wearing white minimalist bra or top. "
            "Beautiful natural silhouette, confident posture. "
            "Warm ivory / off-white background #FFFEFA. Soft premium studio lighting. "
            "Tasteful, medical-aesthetic — not provocative. No text."
        ),
    },
    {
        "file": "card-body.webp",
        "aspect_ratio": "3:4",
        "prompt": (
            "Editorial photography. Woman, 30, toned hourglass figure, wearing neutral beige bikini set. "
            "Side 3/4 view, confident elegant stance. "
            "Warm light grey / ivory background. Studio lighting with soft shadows. "
            "Realistic and tasteful. No text."
        ),
    },
    {
        "file": "clinic-interior.webp",
        "aspect_ratio": "16:9",
        "prompt": (
            "Architectural interior photography. Luxury premium plastic surgery clinic reception area. "
            "Warm ivory walls #F6F3F0, marble accents, soft ambient lighting with cyan (#03B7DF) accent strip. "
            "Modern minimalist design — clean lines, comfortable chairs, plants. "
            "Tbilisi or European premium clinic feel. High-end, professional, calming. No people. No text."
        ),
    },
    {
        "file": "consultation-room.webp",
        "aspect_ratio": "16:9",
        "prompt": (
            "Interior photography. Premium medical consultation room. Elegant doctor office in plastic surgery clinic. "
            "Warm ivory tones #F6F3F0, wooden desk, modern equipment discreetly placed. "
            "Large window with soft natural daylight. Minimal, clean, professional. No people. No text."
        ),
    },
]

def create_task(job):
    r = requests.post(f"{BASE}/createTask", headers=HEADERS, json={
        "model": "flux-2/pro-text-to-image",
        "input": {"prompt": job["prompt"], "aspect_ratio": job["aspect_ratio"], "resolution": "1K"}
    }, timeout=30)
    r.raise_for_status()
    d = r.json()
    return d.get("data", {}).get("taskId") or d.get("taskId")

def wait_for(task_id, limit=300):
    t = time.time()
    while time.time() - t < limit:
        r = requests.get(f"{BASE}/recordInfo?taskId={task_id}", headers=HEADERS, timeout=30)
        d = r.json().get("data") or {}
        state = d.get("state") or d.get("status")
        if state == "success":
            import json
            result = d.get("resultJson") or d.get("result", {})
            if isinstance(result, str):
                result = json.loads(result)
            urls = result.get("resultUrls") or result.get("images") or []
            return urls[0] if urls else None
        if state in ("fail", "failed", "error"):
            raise RuntimeError(d.get("failMsg") or d.get("message") or "generation failed")
        print(f"  [{task_id[:8]}] {state} …")
        time.sleep(6)
    raise TimeoutError(f"timeout for {task_id}")

def download(url, path):
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=120)
    r.raise_for_status()
    with open(path, "wb") as f:
        f.write(r.content)

def main():
    tasks = []
    for job in JOBS:
        out = os.path.join(OUT_DIR, job["file"])
        if os.path.exists(out):
            print(f"skip {job['file']} (exists)")
            continue
        print(f"submit {job['file']} …")
        tid = create_task(job)
        print(f"  → task {tid}")
        tasks.append((job, tid))

    for job, tid in tasks:
        out = os.path.join(OUT_DIR, job["file"])
        print(f"wait {job['file']} [{tid[:8]}] …")
        url = wait_for(tid)
        if url:
            print(f"  download → {out}")
            download(url, out)
            print(f"  OK: {job['file']}")
        else:
            print(f"  WARN: no URL for {job['file']}")

    print("done.")

if __name__ == "__main__":
    main()
