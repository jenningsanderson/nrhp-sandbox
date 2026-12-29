---
nrhp_ref: '07001232'
nrhp_refs_all:
- '07001232'
name: St. Philip's Episcopal Church
state: montana
county: Rosebud
county_slug: rosebud
city: Rosebud
address: 701 Main St.
gers_id: 3be83b52-0116-4e78-a061-ad43e01cd220
status: finished
publishable: true
held_reason: null
lon: -106.440497
lat: 46.2758448
eave_height_m: 5.0
total_height_m: 9.62
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001232.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001232.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001232
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: OSM footprint 7.3x13.5m rotated NNE fits main block, but its entry protrusion is
    offset east of centre while nomination says centered entry; model centers entry per text, so entry
    may sit ~0.9m west of footprint protrusion.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/07001232.py
model_file: models/montana/rosebud/models-by-gers/3be83b52-0116-4e78-a061-ad43e01cd220.gltf
index: models/montana/rosebud/index.yaml
---

# 07001232 — St. Philip's Episcopal Church

701 Main St., Rosebud, Rosebud County, Montana.

Status **finished**. GERS `3be83b52-0116-4e78-a061-ad43e01cd220`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07001232.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, rectangular, square-notched log church rests on a concrete foundation
- steeplypitched front-gable roof
- square, hip-roofed bell tower at the south end of the ridge
- Wood shingles fill the front (south) gable end
- logs and thick concrete daubing are painted dark brown
- centered, gabled log entry

## Footprint mismatch

OSM footprint 7.3x13.5m rotated NNE fits main block, but its entry protrusion is offset east of centre while nomination says centered entry; model centers entry per text, so entry may sit ~0.9m west of footprint protrusion.

## Gaps

- TEXT ONLY: Photos PDF p.1 is NPS not-digitized placeholder, no photo comparison possible
- Eave/ridge estimated from 1-story steep-gable proportions; no Overture height; tower total retains manifest 9.62m
- Red stained-glass surround and scalloped shingle pattern simplified (single accent/trim palette)
- Bell tower cladding/opening detail not described beyond square hip-roofed

## Judge / review summary

_No judge/review summary recorded in index.yaml._
