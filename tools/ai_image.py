"""Makes an illustration with the local picture generator (ComfyUI + Z-Image-Turbo).

    python3 tools/ai_image.py <out.webp> "<prompt>" [--size 768x432] [--seed 1]

The ComfyUI server must be running on 127.0.0.1:8188
(bash ~/Picture-generator/linux/start-studio.sh --server). The recipe is the one
in Picture-generator/ours/make-picture.mjs: 8 steps, res_multistep, shift 3.
The result is saved as WebP (quality 82), small enough for the app's assets.
"""
import argparse
import io
import json
import os
import time
import urllib.request
import uuid

from PIL import Image

SERVER = "http://127.0.0.1:8188"
STYLE = ("Clean modern flat vector illustration for an educational programming app, "
         "soft pastel colors, simple shapes, plenty of empty space, no text, no letters, no numbers, no watermark. ")


def recipe(text, seed, width, height, prefix):
    return {
        "unet": {"class_type": "UNETLoader", "inputs": {"unet_name": "z_image_turbo_int8_convrot.safetensors", "weight_dtype": "default"}},
        "clip": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen_3_4b_fp8_mixed.safetensors", "type": "lumina2", "device": "default"}},
        "vae": {"class_type": "VAELoader", "inputs": {"vae_name": "ae.safetensors"}},
        "words": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["clip", 0], "text": text}},
        "none": {"class_type": "ConditioningZeroOut", "inputs": {"conditioning": ["words", 0]}},
        "blank": {"class_type": "EmptySD3LatentImage", "inputs": {"width": width, "height": height, "batch_size": 1}},
        "shift": {"class_type": "ModelSamplingAuraFlow", "inputs": {"model": ["unet", 0], "shift": 3}},
        "draw": {"class_type": "KSampler", "inputs": {
            "model": ["shift", 0], "positive": ["words", 0], "negative": ["none", 0], "latent_image": ["blank", 0],
            "seed": seed, "steps": 8, "cfg": 1, "sampler_name": "res_multistep", "scheduler": "simple", "denoise": 1}},
        "picture": {"class_type": "VAEDecode", "inputs": {"samples": ["draw", 0], "vae": ["vae", 0]}},
        "save": {"class_type": "SaveImage", "inputs": {"images": ["picture", 0], "filename_prefix": prefix}},
    }


def call(path, body=None):
    req = urllib.request.Request(SERVER + path, data=None if body is None else json.dumps(body).encode(),
                                 headers={"content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("prompt")
    ap.add_argument("--size", default="768x432")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--raw", action="store_true", help="do not prepend the app's illustration style")
    a = ap.parse_args()
    w, h = (int(x) for x in a.size.split("x"))
    text = a.prompt if a.raw else STYLE + a.prompt
    started = time.time()
    sent = json.loads(call("/prompt", {"prompt": recipe(text, a.seed, w, h, "logicode/img"), "client_id": str(uuid.uuid4())}))
    pid = sent["prompt_id"]
    while True:
        time.sleep(1.5)
        hist = json.loads(call(f"/history/{pid}")).get(pid)
        if hist:
            break
        if time.time() - started > 900:
            raise SystemExit("no picture after 15 minutes")
    if hist["status"].get("status_str") != "success":
        raise SystemExit(f"failed: {json.dumps(hist['status'])[:500]}")
    info = hist["outputs"]["save"]["images"][0]
    q = urllib.parse.urlencode({"filename": info["filename"], "subfolder": info["subfolder"], "type": info["type"]})
    png = call(f"/view?{q}")
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    Image.open(io.BytesIO(png)).convert("RGB").save(a.out, "WEBP", quality=82, method=6)
    print(f"{a.out}: {w}x{h}, seed {a.seed}, {time.time() - started:.0f} s")


if __name__ == "__main__":
    import urllib.parse  # noqa: E402
    main()
