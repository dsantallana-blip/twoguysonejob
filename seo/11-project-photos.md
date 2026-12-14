# Real project photos: how to supply and publish them

The site is ready for authentic Houston (and San Antonio) job photos. Every service page has a gallery slot (`{{gallery:TAG|Heading}}`) that **stays invisible until a photo with that tag exists**. Empty galleries never show.

Rules: only photos of jobs Two Guys One Job actually did. No stock, AI-generated or manufacturer marketing images presented as our work. No customer faces, house numbers, license plates or street signs without permission. Location = city or neighbourhood, never a street address.

## What to send (owner)

1. A folder of original photos (JPG or PNG; on iPhone, set Camera → Formats → "Most Compatible", or export as JPG). Full resolution is fine, because the script shrinks them.
2. A `captions.csv` in the same folder (Excel/Google Sheets → "Save as CSV"):

| file | tags | city | caption | alt |
|---|---|---|---|---|
| IMG_2041.jpg | playset houston-featured | Sugar Land | Backyard Discovery cedar playset, built in one day | Wooden playset with green slide and two swings in a fenced backyard |
| IMG_2107.jpg | gazebo-pergola | Bellaire | 12×14 hardtop gazebo anchored to a concrete patio | Brown aluminum hardtop gazebo on a concrete patio |

- **tags** (space-separated; a photo can go on several pages): `houston-featured` (Houston hub), `playset` (playsets and swing sets), `gazebo-pergola`, `trampoline`, `basketball-hoop`, `furniture`, `fitness`, `handyman`, `commercial-installation`, `christmas-lights`, `demolition`, `junk-removal`, `fencing`, `site-clearing`, `commercial`.
- **caption**: short and factual. Brand/model only if true. Size and time only if known.
- **alt**: describe what is visible, for screen readers and Google Images.
- Best shots: the finished product from 2–3 angles, a before/after of the empty yard, and the team at work if you're comfortable. Landscape or portrait both work. Avoid blurry, dark or cluttered photos.

Share the folder via Google Drive/Dropbox, or add it to the repo **outside** the public folders (for example a local folder you don't commit). The repo is public, so originals with GPS data must never be committed.

## What the script does

```bash
python3 site-src/add_photos.py /path/to/folder/captions.csv --dry-run   # check first
python3 site-src/add_photos.py /path/to/folder/captions.csv
python3 site-src/build.py --check
```

- Rotates each photo upright and removes **all metadata, including GPS location** (which could reveal a customer's or the owner's home).
- Resizes to a maximum of 1600 px and saves WebP at quality 80 (typically 100–300 KB).
- Saves to `assets/img/projects/<tag>-<city>-<caption>.webp`, a descriptive filename that helps image search.
- Appends an entry to `site-src/photos.json`. Width and height are recorded to avoid layout shift. Images are lazy-loaded and open in the lightbox.
- Refuses rows that are missing a caption or alt, use unknown tags, or contain something that looks like a street address.

After building, check the pages in the Netlify deploy preview, then commit `assets/img/projects/`, `site-src/photos.json` and the rebuilt pages.

## Also use the photos on the Google Business Profile

Upload the same real photos to the relevant GBP (Houston photos to a Houston profile if one is created; San Antonio photos to the existing profile). Add new ones regularly rather than all at once.
