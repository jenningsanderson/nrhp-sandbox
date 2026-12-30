---
nrhp_ref: '90000087'
nrhp_refs_all:
- '90000087'
name: Forsyth Water Pumping Station
state: montana
county: Rosebud
county_slug: rosebud
city: Forsyth
address: 3rd Ave. at the Yellowstone River
gers_id: 0ffb28fa-debe-4d13-b94c-4a5a8202473a
status: finished
publishable: true
held_reason: null
lon: -106.69013737999998
lat: 46.26638208
eave_height_m: 4.4
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000087
  review: pipeline/manual-review/90000087-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000087.py
model_file: models/montana/rosebud/models-by-gers/0ffb28fa-debe-4d13-b94c-4a5a8202473a.gltf
index: models/montana/rosebud/index.yaml
anchor:
  lon: -106.69013737999998
  lat: 46.26638208
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/rosebud-chouteau-churn/phase1.json
  footprint_wkb_hex: 01030000000100000005000000babc395c2bac5ac0fa7c94111722474044334fae29ac5ac05f84848318224740736c98fc2aac5ac07b91bf6a1b224740e9f582aa2cac5ac0168acff819224740babc395c2bac5ac0fa7c941117224740
  bbox:
  - -106.6902262
  - 46.266329
  - -106.690044
  - 46.2664617
  index_anchor_offset_m: 1.44
---

# 90000087 — Forsyth Water Pumping Station

3rd Ave. at the Yellowstone River, Forsyth, Rosebud County, Montana.

Status **finished**. GERS `0ffb28fa-debe-4d13-b94c-4a5a8202473a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000087.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Windows largely blocked in 1989 photo; modeled as 2/2 per text remnants
- Roof slight slope approximated

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/90000087-REVIEW.md`._
