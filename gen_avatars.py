#!/usr/bin/env python3
"""Generate review avatars via kie.ai API"""
import os, json, time, urllib.request, urllib.error

API_KEY = "893ba0674cc590133d98622b72a8319d"
OUT_DIR = "/home/lena/selara-website/public/avatars"
os.makedirs(OUT_DIR, exist_ok=True)

AVATARS = [
    {
        "id": "anna",
        "prompt": "Professional portrait photo of a beautiful Russian woman, 30 years old, brown hair, natural makeup, warm smile, soft studio lighting, light grey background, headshot, photorealistic, high quality, 512x512",
        "neg": "ugly, deformed, cartoon, text, watermark, logo, nudity"
    },
    {
        "id": "sofia",
        "prompt": "Professional portrait photo of an attractive European woman, 35 years old, blonde hair, elegant appearance, natural makeup, confident smile, soft studio lighting, light background, headshot, photorealistic, high quality, 512x512",
        "neg": "ugly, deformed, cartoon, text, watermark, logo, nudity"
    },
    {
        "id": "leila",
        "prompt": "Professional portrait photo of a beautiful Middle Eastern woman, 28 years old, dark hair, natural makeup, warm smile, soft studio lighting, light grey background, headshot, photorealistic, high quality, 512x512",
        "neg": "ugly, deformed, cartoon, text, watermark, logo, nudity"
    },
    {
        "id": "marina",
        "prompt": "Professional portrait photo of an attractive Kazakh woman, 32 years old, dark hair, elegant appearance, natural makeup, warm smile, soft studio lighting, light background, headshot, photorealistic, high quality, 512x512",
        "neg": "ugly, deformed, cartoon, text, watermark, logo, nudity"
    },
    {
        "id": "yulia",
        "prompt": "Professional portrait photo of a beautiful Slavic woman, 40 years old, light brown hair, sophisticated appearance, natural makeup, gentle smile, soft studio lighting, light grey background, headshot, photorealistic, high quality, 512x512",
        "neg": "ugly, deformed, cartoon, text, watermark, logo, nudity"
    },
]

def generate_image(prompt, neg_prompt, model="flux-dev"):
    payload = json.dumps({
        "prompt": prompt,
        "negative_prompt": neg_prompt,
        "model": model,
        "width": 512,
        "height": 512,
        "num_inference_steps": 25,
        "guidance_scale": 7.0,
        "num_images": 1
    }).encode()

    req = urllib.request.Request(
        "https://api.kie.ai/v1/images/generations",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {API_KEY}"
        }
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())

def download(url, path):
    urllib.request.urlretrieve(url, path)

for av in AVATARS:
    out_path = os.path.join(OUT_DIR, f"{av['id']}.jpg")
    if os.path.exists(out_path):
        print(f"  {av['id']} — already exists, skip")
        continue

    print(f"  Generating {av['id']}...", end=" ", flush=True)
    try:
        result = generate_image(av["prompt"], av["neg"])
        print(f"response: {json.dumps(result)[:200]}")

        # Try to extract image URL from various response formats
        img_url = None
        if "data" in result and result["data"]:
            item = result["data"][0]
            img_url = item.get("url") or item.get("b64_json")
        elif "images" in result and result["images"]:
            img_url = result["images"][0].get("url")
        elif "url" in result:
            img_url = result["url"]

        if img_url and img_url.startswith("http"):
            download(img_url, out_path)
            print(f"OK → {out_path}")
        elif img_url:
            # base64
            import base64
            with open(out_path, "wb") as f:
                f.write(base64.b64decode(img_url))
            print(f"OK (b64) → {out_path}")
        else:
            print(f"UNKNOWN response format: {result}")
    except Exception as e:
        print(f"ERROR: {e}")
    time.sleep(2)

print("\nDone.")
