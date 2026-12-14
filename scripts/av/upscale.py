#!/usr/bin/env python3
"""Escala ilustraciones sin perder detalle (Real-ESRGAN vía spandrel, CPU o GPU).

Uso: python3 scripts/av/upscale.py ENTRADA SALIDA [--modelo anime|photo|RUTA.pth] [--ancho 2160]
  anime = RealESRGAN_x4plus_anime_6B (ilustración, líneas limpias)
  photo = RealESRGAN_x4plus (fotos / texturas)
  --ancho reduce después con Lanczos (por defecto 2160 = 2x de 1080 para Shorts).
ENTRADA puede ser una carpeta: procesa todos los .png/.jpg/.webp.
"""
import argparse, os, sys
from pathlib import Path

MODELS = Path(os.environ.get("AV_MODELS", Path.home() / ".cache/av-models"))
ALIAS = {"anime": "RealESRGAN_x4plus_anime_6B.pth", "photo": "RealESRGAN_x4plus.pth"}


def load(name):
    import torch, spandrel
    path = Path(name) if name.endswith(".pth") else MODELS / ALIAS[name]
    if not path.exists():
        sys.exit(f"Falta el modelo {path}. Corre .claude/hooks/session-start.sh")
    m = spandrel.ModelLoader().load_from_file(str(path)).eval()
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    torch.set_num_threads(os.cpu_count() or 4)
    return m.to(dev), dev


def run(model, dev, img, tile=256, pad=16):
    import numpy as np, torch
    from PIL import Image
    alpha = img.getchannel("A") if img.mode == "RGBA" else None
    x = torch.from_numpy(np.asarray(img.convert("RGB"), dtype=np.float32) / 255).permute(2, 0, 1)[None].to(dev)
    s = model.scale; _, _, h, w = x.shape
    out = torch.zeros(1, 3, h * s, w * s)
    with torch.inference_mode():
        for y0 in range(0, h, tile):
            for x0 in range(0, w, tile):
                y1, x1 = min(y0 + tile, h), min(x0 + tile, w)
                ya, xa = max(y0 - pad, 0), max(x0 - pad, 0)
                yb, xb = min(y1 + pad, h), min(x1 + pad, w)
                r = model(x[:, :, ya:yb, xa:xb]).cpu()
                out[:, :, y0*s:y1*s, x0*s:x1*s] = r[:, :, (y0-ya)*s:(y0-ya+y1-y0)*s, (x0-xa)*s:(x0-xa+x1-x0)*s]
    arr = (out[0].clamp(0, 1).permute(1, 2, 0).numpy() * 255).round().astype("uint8")
    res = Image.fromarray(arr)
    if alpha is not None:
        res.putalpha(alpha.resize(res.size, Image.LANCZOS))
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada"); ap.add_argument("salida")
    ap.add_argument("--modelo", default="anime"); ap.add_argument("--ancho", type=int, default=2160)
    ap.add_argument("--tile", type=int, default=256)
    a = ap.parse_args()
    from PIL import Image
    src = Path(a.entrada)
    files = sorted(p for p in src.iterdir() if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}) if src.is_dir() else [src]
    model, dev = load(a.modelo)
    for f in files:
        dst = Path(a.salida) / (f.stem + ".png") if src.is_dir() else Path(a.salida)
        dst.parent.mkdir(parents=True, exist_ok=True)
        img = run(model, dev, Image.open(f), a.tile)
        if a.ancho and img.width > a.ancho:
            img = img.resize((a.ancho, round(img.height * a.ancho / img.width)), Image.LANCZOS)
        img.save(dst, optimize=True)
        print(f"{f.name} -> {dst} {img.width}x{img.height}")


if __name__ == "__main__":
    main()
