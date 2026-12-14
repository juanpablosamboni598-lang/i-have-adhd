#!/usr/bin/env python3
"""Descarga efectos de sonido con licencia comercial libre y los ordena por categoría.

Fuentes:
  hf        Muestra CC0 de SFXMint en Hugging Face (294 mp3, sin cuenta). Por defecto.
  sfxmint   Catálogo completo CC0 de SFXMint (7.335 sonidos, WAV). Necesita acceso a sfxmint.com.
  freesound Freesound filtrado a CC0. Necesita FREESOUND_API_KEY (gratis) y acceso a freesound.org.
Uso:
  python3 scripts/av/sfx_fetch.py hf
  python3 scripts/av/sfx_fetch.py sfxmint --categoria "Transitions & Whooshes" --limite 40
  python3 scripts/av/sfx_fetch.py freesound --buscar whoosh --categoria transiciones --limite 20
Todo queda en assets/sfx/<categoría>/ y se anota en assets/sfx/MANIFEST.csv.
"""
import argparse, csv, json, os, re, sys, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "assets" / "sfx"
HF = "https://huggingface.co/datasets/flreey/sfxmint-cc0-sound-effects/resolve/main/"
FIELDS = ["archivo", "categoria", "titulo", "duracion_s", "licencia", "fuente", "url"]
CAT = {  # categorías SFXMint -> carpetas cortas
    "Transitions & Whooshes": "transiciones-whoosh", "Impacts & Hits": "impactos",
    "UI & Notification Sounds": "ui-pops-clicks", "Success & Feedback": "exito-feedback",
    "Cartoon Sounds": "cartoon-comedia", "Magic & Sci-Fi": "magia-scifi",
    "Horror & Suspense": "suspenso", "Ambience & Nature": "ambiente",
    "Human Sounds": "humanos", "Crowd Sounds": "multitud", "Paper & Fabric": "papel-tela",
    "Office & Tech": "oficina-tech", "8-bit & Retro Game Sounds": "retro-8bit",
    "Instrument Hits": "instrumentos", "Footsteps": "pasos", "Water Sounds": "agua",
    "Fire & Electricity": "fuego-electricidad", "Mechanical Sounds": "mecanicos",
    "Door Sounds": "puertas", "Glass & Ceramic": "vidrio", "Household & Kitchen": "casa-cocina",
    "Animal Sounds": "animales", "Vehicle Sounds": "vehiculos",
}


def slug(s): return CAT.get(s) or re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "otros"


def get(url, dst=None, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": "sfx-fetch/1.0", **(headers or {})})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    if dst:
        dst.parent.mkdir(parents=True, exist_ok=True); dst.write_bytes(data)
    return data


def manifest_add(rows):
    m = ROOT / "MANIFEST.csv"; old = {}
    if m.exists():
        old = {r["archivo"]: r for r in csv.DictReader(m.open())}
    for r in rows: old[r["archivo"]] = r
    with m.open("w", newline="") as f:
        w = csv.DictWriter(f, FIELDS, lineterminator="\n"); w.writeheader(); w.writerows(sorted(old.values(), key=lambda r: r["archivo"]))


def catalog():
    return list(csv.DictReader(get(HF + "catalog.csv").decode().splitlines()))


def from_hf(a):
    by_id = {r["id"]: r for r in catalog()}
    files = json.loads(get("https://huggingface.co/api/datasets/flreey/sfxmint-cc0-sound-effects/tree/main/sample?limit=1000"))
    rows = []
    for f in files:
        if not f["path"].endswith(".mp3"): continue
        name = Path(f["path"]).name; meta = by_id.get(Path(name).stem, {})
        cat = slug(meta.get("category", "otros")); dst = ROOT / cat / name
        if not dst.exists(): get(HF + f["path"], dst)
        rows.append(dict(archivo=f"{cat}/{name}", categoria=cat, titulo=meta.get("title", ""),
                         duracion_s=meta.get("duration_s", ""), licencia="CC0-1.0",
                         fuente="SFXMint (Hugging Face)", url=meta.get("page_url", "")))
    return rows


def from_sfxmint(a):
    rows = []
    for r in [r for r in catalog() if not a.categoria or r["category"] == a.categoria][: a.limite]:
        cat = slug(r["category"]); dst = ROOT / cat / (r["id"] + ".wav")
        if not dst.exists(): get(r["wav_url"], dst)
        rows.append(dict(archivo=f"{cat}/{dst.name}", categoria=cat, titulo=r["title"], duracion_s=r["duration_s"],
                         licencia="CC0-1.0", fuente="SFXMint", url=r["page_url"]))
    return rows


def from_freesound(a):
    key = os.environ.get("FREESOUND_API_KEY") or sys.exit("Falta FREESOUND_API_KEY (gratis en freesound.org/apiv2/apply)")
    q = urllib.parse.urlencode({"query": a.buscar, "filter": 'license:"Creative Commons 0"', "page_size": a.limite,
                                "fields": "id,name,duration,previews,url,license", "token": key})
    res = json.loads(get("https://freesound.org/apiv2/search/text/?" + q))["results"]
    cat = slug(a.categoria or a.buscar); rows = []
    for r in res:
        dst = ROOT / cat / f"freesound-{r['id']}.mp3"
        if not dst.exists(): get(r["previews"]["preview-hq-mp3"], dst)
        rows.append(dict(archivo=f"{cat}/{dst.name}", categoria=cat, titulo=r["name"], duracion_s=round(r["duration"], 2),
                         licencia="CC0-1.0", fuente="Freesound", url=r["url"]))
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("fuente", choices=["hf", "sfxmint", "freesound"])
    ap.add_argument("--categoria"); ap.add_argument("--buscar", default="whoosh"); ap.add_argument("--limite", type=int, default=30)
    a = ap.parse_args()
    rows = {"hf": from_hf, "sfxmint": from_sfxmint, "freesound": from_freesound}[a.fuente](a)
    manifest_add(rows); print(f"{len(rows)} sonidos en {ROOT}")


if __name__ == "__main__":
    main()
