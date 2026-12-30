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
lon: -106.44047256666666
lat: 46.275810222222226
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
anchor:
  lon: -106.44047256666666
  lat: 46.275810222222226
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000d6da45e22f9c5ac085a7a1574d234740589fbcd9309c5ac030833122512347409943f751329c5ac0725e526b50234740ab3e575b319c5ac0f10170a24c234740abb420ef309c5ac0912749d74c234740b7a7f5c8309c5ac015f2f7414c234740b8c19a14309c5ac08bc635994c234740e16e5a3a309c5ac0de7cd92c4d234740d6da45e22f9c5ac085a7a1574d234740
  bbox:
  - -106.4405713
  - 46.2757647
  - -106.4404226
  - 46.2759135
  index_anchor_offset_m: 4.26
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
