---
nrhp_ref: '72000740'
nrhp_refs_all:
- '72000740'
name: Parmly Billings Memorial Library
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 2822 Montana Ave.
gers_id: d1249c92-bacd-4642-8eab-76fec53df4c8
status: finished
publishable: true
held_reason: null
lon: -108.505601
lat: 45.7806201
eave_height_m: 8.18
total_height_m: 16.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000740.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000740.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000740
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor: detailed OSM footprint (main/west block, narrower offset east wing, two
    round NW turrets) approximated as rectangles+cylinders; turret centres/radii read from footprint bumps.
    No photo exists to verify the join beyond name/address/footprint form.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/72000740.py
model_file: models/montana/yellowstone/models-by-gers/d1249c92-bacd-4642-8eab-76fec53df4c8.gltf
index: models/montana/yellowstone/index.yaml
---

# 72000740 — Parmly Billings Memorial Library

2822 Montana Ave., Billings, Yellowstone County, Montana.

Status **finished**. GERS `d1249c92-bacd-4642-8eab-76fec53df4c8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/72000740.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- massive walls of rubble faced square sandstone characterize the Romanesque style
- Two turrets frame the staircase that leads to the central floor
- One turret is four stories, the fourth story being an open level encircled by a colonade of seven corinthian columns
- The other turret is three stories high and lacks the open colonade
- Although the present roof is asphalt shingled, the original was red Spanish tile
- Two additional wings were added to the library since its initial construction

## Footprint mismatch

Minor: detailed OSM footprint (main/west block, narrower offset east wing, two round NW turrets) approximated as rectangles+cylinders; turret centres/radii read from footprint bumps. No photo exists to verify the join beyond name/address/footprint form.

## Gaps

- TEXT-ONLY: Photos PDF is NPS not-yet-digitized placeholder and nomination text PDF (6 pp) contains no photographs; sculpted from text + footprint only.
- Which turret is the 4-story colonnade turret is not stated in text; NE turret modeled taller, identity provisional.
- Window bay counts/placement, entrance arch, turret conical caps and east-wing lower eave are inferred Romanesque, not sourced.
- Roof pitch/ridge (12.6m) and turret heights inferred from 'steep roof', story counts and Overture eave height 8.18m; present asphalt shingle modeled, original red Spanish tile noted in script.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
