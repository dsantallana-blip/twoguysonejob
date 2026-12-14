#!/usr/bin/env python3
"""Optimize real project photos and register them in site-src/photos.json.

    python3 site-src/add_photos.py INPUT_FOLDER/captions.csv [--dry-run]

captions.csv (UTF-8, header row) lives next to the original photos:

    file,tags,city,caption,alt
    IMG_2041.jpg,playset houston-featured,Sugar Land,"Backyard Discovery cedar playset, built in one day","Wooden playset with slide and two swings in a fenced backyard"

- file     original filename in the same folder (JPG, PNG or WebP; convert HEIC to JPG first)
- tags     space-separated gallery keys (see VALID_TAGS); a photo can appear on several pages
- city     city or neighborhood only — never a street address
- caption  short, factual, shown under the photo
- alt      what the photo shows, for screen readers and image search

Each photo is rotated upright, stripped of ALL metadata (EXIF, including GPS
location), resized to at most 1600 px on the long edge, saved as WebP (quality 80)
under assets/img/projects/ with a descriptive filename, and appended to photos.json.
Only real photos of the company's own jobs: no stock or AI-generated images.
Then run: python3 site-src/build.py --check
"""
import csv
import json
import pathlib
import re
import sys

from PIL import Image, ImageOps

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "img" / "projects"
MANIFEST = ROOT / "site-src" / "photos.json"
MAX_EDGE = 1600
VALID_TAGS = {
    "houston-featured", "playset", "gazebo-pergola", "trampoline", "basketball-hoop", "furniture",
    "fitness", "handyman", "commercial-installation", "christmas-lights",
    "demolition", "junk-removal", "fencing", "site-clearing", "commercial",
}
STREET = re.compile(r"\d+\s+\w+.*\b(st|street|rd|road|dr|drive|ln|lane|ave|avenue|blvd|ct|court|way)\b", re.I)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    csv_path = pathlib.Path(sys.argv[1]).resolve()
    dry = "--dry-run" in sys.argv
    data = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else {"photos": []}
    used = {p["file"] for p in data["photos"]}
    OUT.mkdir(parents=True, exist_ok=True)
    errors, added = [], []
    with csv_path.open(encoding="utf-8-sig", newline="") as fh:
        for n, row in enumerate(csv.DictReader(fh), start=2):
            row = {k.strip(): (v or "").strip() for k, v in row.items()}
            tags = row.get("tags", "").split()
            bad = [t for t in tags if t not in VALID_TAGS]
            src = csv_path.parent / row.get("file", "")
            if not src.is_file():
                errors.append(f"line {n}: file not found: {src.name}"); continue
            if not tags or bad:
                errors.append(f"line {n}: tags missing or unknown {bad}; valid: {sorted(VALID_TAGS)}"); continue
            if not row.get("caption") or not row.get("alt"):
                errors.append(f"line {n}: caption and alt are required"); continue
            if any(STREET.search(row.get(k, "")) for k in ("city", "caption", "alt")):
                errors.append(f"line {n}: looks like a street address — use city/neighborhood only"); continue
            base = slug(f"{tags[0]}-{row.get('city', '')}-{row['caption']}")[:70].strip("-")
            name, i = f"{base}.webp", 2
            while name in used:
                name, i = f"{base}-{i}.webp", i + 1
            used.add(name)
            with Image.open(src) as im:
                im = ImageOps.exif_transpose(im).convert("RGB")
                im.thumbnail((MAX_EDGE, MAX_EDGE))
                w, h = im.size
                if not dry:
                    clean = Image.new("RGB", im.size)  # fresh image = no EXIF/GPS/XMP carried over
                    clean.paste(im)
                    clean.save(OUT / name, "WEBP", quality=80, method=6)
            entry = {"file": name, "tags": tags, "city": row.get("city", ""), "caption": row["caption"],
                     "alt": row["alt"], "width": w, "height": h}
            data["photos"].append(entry)
            added.append(entry)
    for e in errors:
        print("ERROR", e)
    for a in added:
        kb = (OUT / a["file"]).stat().st_size // 1024 if not dry else 0
        print(f"{'would add' if dry else 'added'} {a['file']} {a['width']}x{a['height']} {kb} KB tags={a['tags']}")
    if not dry and added:
        MANIFEST.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
