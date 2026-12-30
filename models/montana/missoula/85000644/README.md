---
nrhp_ref: '85000644'
nrhp_refs_all:
- '85000644'
name: Northern Pacific Railroad Depot
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: Railroad and Higgins Ave.
gers_id: 344ae000-427e-4ba9-9c09-388bfa8a6d73
status: finished
publishable: true
held_reason: null
lon: -113.99172346666667
lat: 46.875261766666675
eave_height_m: 9.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000644.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000644.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000644
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/85000644.py
model_file: models/montana/missoula/models-by-gers/344ae000-427e-4ba9-9c09-388bfa8a6d73.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99172346666667
  lat: 46.875261766666675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000006000000b6aee29e787f5cc03ebd080907704740248e869d737f5cc03b1279dc0170474061dd1dbe717f5cc0ce21043f05704740e4c4b2f47c7f5cc02d1911d610704740a7751bd47e7f5cc09a0986730d704740b6aee29e787f5cc03ebd080907704740
  bbox:
  - -113.992116
  - 46.8750568
  - -113.9913173
  - 46.8755138
  index_anchor_offset_m: 6.62
---

# 85000644 — Northern Pacific Railroad Depot

Railroad and Higgins Ave., Missoula, Missoula County, Montana.

Status **finished**. GERS `344ae000-427e-4ba9-9c09-388bfa8a6d73`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000644.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- long rectangular brick structure comprised of a three-story center section flanked on the east and west by one-story wings
- central three-story section is divided into six bays and the side wings are divided into four bays
- bays are divided by rusticated brick pilasters with sandstone bases
- terra-cotta decorative urn that supports the capital and encloses the Northern Pacific yin-yang symbol
- center three-story section has a hipped red terra-cotta tile roof
- side wings have a flat built-up roof; high brick parapet capped by terra-cotta tile

## Gaps

- Heights by photo proportion (eave 10.6m, ridge 12.4m, wing parapet 5.2m); manifest 9.6m overture-floors rejected as below center eave - coordinator to update heightNote
- Ground-floor 1982 casement/aluminum-door alterations simplified to arched/rectangular openings
- Canopy posts slender in render; fascia plain (decorative galvanized fascia replaced by aluminum per text)
- Interior not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
