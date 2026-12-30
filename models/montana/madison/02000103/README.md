---
nrhp_ref: '02000103'
nrhp_refs_all:
- '02000103'
name: Byam, Dr. Don L., House
state: montana
county: Madison
county_slug: madison
city: Nevada City
address: Main St.
gers_id: 2bbbaea5-3096-4338-b4b3-7f9932e199f8
status: finished
publishable: true
held_reason: null
lon: -111.96843656000001
lat: 45.307445539999996
eave_height_m: 5.55
total_height_m: 8.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000103.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000103.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000103
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 69m2 rect matches documented 18x40ft main block; addition/jail not in
    footprint
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/02000103.py
model_file: models/montana/madison/models-by-gers/2bbbaea5-3096-4338-b4b3-7f9932e199f8.gltf
index: models/montana/madison/index.yaml
anchor:
  lon: -111.96843656000001
  lat: 45.307445539999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000003154493fafd5bc01217dbff5ba7464038c6a931fcfd5bc05be9b5d958a74640b5183c4cfbfd5bc0bbdd81f057a746404bc741aef9fd5bc0720ba7165ba7464003154493fafd5bc01217dbff5ba74640
  bbox:
  - -111.9685177
  - 45.3073712
  - -111.9683643
  - 45.3074951
  index_anchor_offset_m: 11.31
---

# 02000103 — Byam, Dr. Don L., House

Main St., Nevada City, Madison County, Montana.

Status **finished**. GERS `2bbbaea5-3096-4338-b4b3-7f9932e199f8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000103.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 69m2 rect matches documented 18x40ft main block; addition/jail not in footprint

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02000103 Byam, Dr. Don L., House — manual review**

- GERS: `2bbbaea5-3096-4338-b4b3-7f9932e199f8`  City: Nevada City  Address: Main St.
- Script: `pipeline/manual/02000103.py`  Model: `models/montana/by-gers/2bbbaea5-3096-4338-b4b3-7f9932e199f8/model.gltf` (68703 bytes, 434 tris, eave 5.55m total 8.75m)
- Sources viewed: nomination Text PDF Section 7/description (pdftotext, cache `conflation/batch2/cache/02000103-Text.pdf`) + Photos PDF pages rendered and viewed (cache `conflation/batch2/cache/02000103-Photos.pdf`; Photos PDF pp.1,3,5 house SW/SE/NE; pp.7,9,11 jail (not modeled, outside footprint)). No text-only/substitute: both PDFs fetched 200, cache-first sequential.
- Renders: render1, render2 in ``; iterations=2.
- Held: False (publishable)

### Evidence
- Text: 2st frame 18x40ft, 1870s gable front, board-and-batten sides, wood shingle gable perpendicular to street, 6/6 windows (front 1 up, 2+door offset right down), brick chimneys front+rear gable peaks, 14x20 shed addition left rear, rear Ives jail cabin
- Photos SW/SE/NE viewed: dark weathered vertical boards, steep gable, peak chimneys, boardwalk

### Iteration (render vs photo)
Render1 side-only; render2 az160 SW front+side: gable front door offset, 6/6 panels, peak chimneys, boardwalk vs SW photo. Shed addition/jail outside footprint omitted.
Render2 viewed and compared with nomination photo(s); largest discrepancies fixed above. Remaining differences are simplification, not massing.

### Footprint / mismatch
Footprint 69m2 rect matches documented 18x40ft main block; addition/jail not in footprint

### Gaps / inference (labeled)
- 14x20ft shed addition and George Ives jail are outside the matched footprint and omitted (labeled, not invented inside it)
- 6-over-6 lights simplified to panels; muslin/wallpaper interior not modeled
- Height: 2 stories + steep gable from text/photos; Overture height 3.02m is main-block underestimate, not used

### Independent review tranche 4 (2026-12-27, reviewer did not sculpt)

- Verdict: **fixed** — publishable; cache text read (`conflation/batch2/cache/02000103-Text.pdf`), photos + render2 viewed, script/metadata challenged.
- Footprint fit: 69m2 rect matches documented 18x40ft main block; publishable for main block only
- Largest discrepancies fixed: Removed invented upper side windows; sides near-blank per SE/NE photos; Rear door removed (belongs to omitted shed addition); chimneys slimmed, ridge lowered.
- Render3: render3 (az290, z-buffer via _independent_review_helpers.render_z; viewed and iterated — painter render hid columns/panels, prism segment bug fixed in _t4_helpers).
- Remaining gaps: 14x20ft shed addition + Ives jail outside footprint remain omitted - largest known omission, labeled.
- Output: model.gltf 50264 bytes, 306 tris, eave 5.55m total 8.55m; metadata iterations=3, independentReview+gaps recorded.
