#!/usr/bin/env python3
"""Poll remaining tasks and resubmit bust with safe prompt"""
import requests, time, os, json

API_KEY = "893ba0674cc590133d98622b72a8319d"
BASE    = "https://api.kie.ai/api/v1/jobs"
HEADERS = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
OUT_DIR = "/home/lena/selara-website/public"

PENDING = [
    ("card-body.webp",         "9380f93eeb6c83a9a2d40a64012d1aa8"),
    ("clinic-interior.webp",   "3769d9d8e0049780a17929e4e162d067"),
    ("consultation-room.webp", "4231acb4496bfa5c1138aac55ac49c32"),
]

RESUBMIT = [
    {
        "file": "card-bust.webp",
        "aspect_ratio": "3:4",
        "prompt": (
            "Editorial fashion portrait photography. Elegant woman, 28, wearing a structured couture blazer, "
            "confident and graceful posture. Studio photography. "
            "Warm ivory background #FFFEFA. Soft premium studio lighting. "
            "High fashion aesthetic, clean and elegant. No text."
        ),
    },
]

def wait_for(task_id, limit=300):
    t = time.time()
    while time.time() - t < limit:
        r = requests.get(f"{BASE}/recordInfo?taskId={task_id}", headers=HEADERS, timeout=30)
        d = r.json().get("data") or {}
        state = d.get("state") or d.get("status")
        if state == "success":
            result = d.get("resultJson") or d.get("result", {})
            if isinstance(result, str):
                result = json.loads(result)
            urls = result.get("resultUrls") or result.get("images") or []
            return urls[0] if urls else None
        if state in ("fail", "failed", "error"):
            raise RuntimeError(d.get("failMsg") or "fail")
        print(f"  [{task_id[:8]}] {state} …")
        time.sleep(6)
    raise TimeoutError(task_id)

def download(url, path):
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=120)
    r.raise_for_status()
    with open(path, "wb") as f:
        f.write(r.content)

def create_task(job):
    r = requests.post(f"{BASE}/createTask", headers=HEADERS, json={
        "model": "flux-2/pro-text-to-image",
        "input": {"prompt": job["prompt"], "aspect_ratio": job["aspect_ratio"], "resolution": "1K"}
    }, timeout=30)
    r.raise_for_status()
    d = r.json()
    return d.get("data", {}).get("taskId") or d.get("taskId")

# Poll existing
for fname, tid in PENDING:
    out = os.path.join(OUT_DIR, fname)
    if os.path.exists(out):
        print(f"skip {fname}")
        continue
    print(f"poll {fname} [{tid[:8]}] …")
    try:
        url = wait_for(tid)
        if url:
            download(url, out)
            print(f"  OK: {fname}")
        else:
            print(f"  no URL for {fname}")
    except Exception as e:
        print(f"  ERR {fname}: {e}")

# Resubmit safe
for job in RESUBMIT:
    out = os.path.join(OUT_DIR, job["file"])
    if os.path.exists(out):
        print(f"skip {job['file']}")
        continue
    print(f"submit {job['file']} …")
    tid = create_task(job)
    print(f"  → {tid}")
    try:
        url = wait_for(tid)
        if url:
            download(url, out)
            print(f"  OK: {job['file']}")
    except Exception as e:
        print(f"  ERR {job['file']}: {e}")

print("done.")
