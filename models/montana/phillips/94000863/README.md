---
nrhp_ref: '94000863'
nrhp_refs_all:
- '94000863'
name: Clack, H. Earl, Service Station
state: montana
county: Phillips
county_slug: phillips
city: Saco
address: US 2, S side
gers_id: e746c02a-f4f0-44f3-b35c-0d2cf62a5b39
status: finished
publishable: true
held_reason: null
lon: -107.34453375999999
lat: 48.45646746
eave_height_m: 3.7
total_height_m: 3.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000863.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000863.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000863
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/94000863.py
model_file: models/montana/phillips/models-by-gers/e746c02a-f4f0-44f3-b35c-0d2cf62a5b39.gltf
index: models/montana/phillips/index.yaml
anchor:
  lon: -107.34453375999999
  lat: 48.45646746
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000b9420e000bd65ac045ed235c6d3a4840104e55eb0ed65ac01a7cabbf6f3a4840c8563c9a0fd65ac08638d6c56d3a4840714bf5ae0bd65ac0466925636b3a4840b9420e000bd65ac045ed235c6d3a4840
  bbox:
  - -107.3447023
  - 48.4564022
  - -107.3444214
  - 48.4565353
  index_anchor_offset_m: 19.25
---

# 94000863 — Clack, H. Earl, Service Station

US 2, S side, Saco, Phillips County, Montana.

Status **finished**. GERS `e746c02a-f4f0-44f3-b35c-0d2cf62a5b39`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000863.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**94000863 Clack, H. Earl, Service Station — manual review**

- GERS: `e746c02a-f4f0-44f3-b35c-0d2cf62a5b39`  City: Saco
- Script: `pipeline/manual/94000863.py`  Model: `models/montana/by-gers/e746c02a-f4f0-44f3-b35c-0d2cf62a5b39/model.gltf` (77955 bytes, 498 tris, eave 3.7m total 3.85m)
- Sources viewed: nomination Text PDF (Section 7 / inventory description, pdftotext) + Photos PDF pages rendered pdftoppm and viewed. Photos 1/4 + Sec7.
- Renders: render1, render2 (z-buffer review render in script; builder painter render had diagonal artifacts)

### Evidence
- Text: flat stucco, office E/bay W, semicircular canopy 2 poles, 16-light windows, overhead door, orange chevrons, east post shelter
- Photos1/4 viewed: rounded canopy fascia, grid glazing, white stucco

### Iteration (render vs photo)
Render1: back/south view, canopy behind, office/bay mirrored. Fixed: north-front azimuth, office east under semicircular canopy, bay west overhead door+grid, chevrons.
Render2 viewed and compared with nomination photo(s) above; largest discrepancies fixed. Remaining differences are simplification, not massing.

### Footprint / mismatch
Footprint 19.4x7.3 incl canopy+shelter; building 12.5x6.2 rooted centroid/axis

### Gaps / inference (labeled)
- Canopy exact radius estimated from photo
- Rear windows boarded per text, shown dark
- Shelter is 1960s non-historic addition, included labeled

### Independent review 2026-12-24 — FIXED
- Sources re-read/re-viewed: nomination text cache `conflation/batch2/cache/94000863.pdf` + NPS Photos PDF (fetched, pages rendered and viewed) + render2 + script/metadata.
- Overhead door dark brown -> light paneled with 8x2 16-light grid (text/photo1); canopy fascia orange/thin -> deep white; canopy poles + shelter posts thickened (were invisible/floating); office 16-light muntin grids added; opening frames white, orange only on chevrons.
- Render3: render3 viewed against photo(s); metadata iterations=3, renders list updated.
