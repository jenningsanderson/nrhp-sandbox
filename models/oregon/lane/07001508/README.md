---
nrhp_ref: 07001508
nrhp_refs_all:
- 07001508
name: Creswell Public Library and Civic Improvement Club Clubhouse
state: oregon
county: Lane
county_slug: lane
city: Creswell
address: 195 S. 2nd St.
gers_id: bbefa7db-0d00-4ab1-b37b-f113137c61b4
status: finished
publishable: true
held_reason: null
lon: -123.02135224285713
lat: 43.916265471428574
eave_height_m: 3.7
total_height_m: 6.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001508.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001508.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001508
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 19.7m incl rear additions, east 8.1m vs 25ft main width; fit good.
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/07001508.py
model_file: models/oregon/lane/models-by-gers/bbefa7db-0d00-4ab1-b37b-f113137c61b4.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.02135224285713
  lat: 43.916265471428574
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000523f14715fc15ec01dc70f9546f54540a20271685bc15ec089d9267046f54540dda7f45d5bc15ec01ca732d648f54540d0c254e95dc15ec0649bafed48f545401da5b7e45dc15ec09f99bbf149f54540dbc6fa615fc15ec0ec9227ff49f54540523f14715fc15ec01dc70f9546f54540
  bbox:
  - -123.0214503
  - 43.9162121
  - -123.0212016
  - 43.9163207
  index_anchor_offset_m: 2.66
---

# 07001508 — Creswell Public Library and Civic Improvement Club Clubhouse

195 S. 2nd St., Creswell, Lane County, Oregon.

Status **finished**. GERS `bbefa7db-0d00-4ab1-b37b-f113137c61b4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07001508.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 19.7m incl rear additions, east 8.1m vs 25ft main width; fit good.

## Gaps

- Porch railing simplified; bell tower removed (not modelled, per text); additions sized to footprint

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**07001508 Creswell Public Library and Civic Improvement Club Clubhouse — manual review (Oregon tranche1 sculpt 3/5)**

Verdict: **publishable**
GERS: bbefa7db-0d00-4ab1-b37b-f113137c61b4 · Creswell, Lane County · 195 S. 2nd St.
Sources: nomination Text+Photos PDFs fetched cache-first sequentially (2s pauses, no 429) into
`conflation/oregon/cache/07001508-Text.pdf` / `07001508-Photos.pdf`; pdftotext description read;
photo pages pdftoppm-rendered and viewed.
URLs: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001508.pdf · https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001508.pdf · https://npgallery.nps.gov/AssetDetail/NRIS/07001508
Script: `pipeline/manual/07001508.py` (bespoke, _oregon_builder footprint-rooted, 90001204 pattern).
Packet: `models/oregon/by-gers/bbefa7db-0d00-4ab1-b37b-f113137c61b4/metadata.json` + `model.gltf` only. Manifest not edited (coordinator).

Evidence:
- Text: 1.5-story front-gable 25x40ft white wood, stone piers, east full-width hipped porch on 4 battered posts, central door, gable vent, rear kitchen gable + woodshed shed
- Photos viewed: white gable front, wide hipped porch, side 3 windows, steep main roof

Footprint fit: Footprint 19.7m incl rear additions, east 8.1m vs 25ft main width; fit good.
Match: confidence high, distance 0.0m, area 186m2, evidence ['NRHP point inside footprint', 'exact Overture address inside/on footprint'].

Iterations (2):
Render1 east gable+hipped porch+south windows vs photos. Render2 unchanged geometry (verified).
Renders: render1, render2 in this directory.
Note: shared render() is painter's-algorithm preview; diagonal roof/wall triangles can
cover openings in PNG that are correctly placed in glTF.

Remaining gaps:
- Porch railing simplified; bell tower removed (not modelled, per text); additions sized to footprint

### Independent review (render3)
Reviewer did not sculpt this model. Cache-first: read cached nomination text/description and viewed cached photo sheets + render2 (no new fetch).
Largest discrepancy: porch lacked railing and posts read thick; gable vent plain. Fix: two porch railing rails, slimmer posts (0.34->0.24m), lower porch hip ridge (3.95->3.62m), framed gable vent, wider steps. Render3 viewed vs photos 1-2. Verdict unchanged: publishable.
Iterations: 3. Renders: render1, render2, render3. Metadata iterations=3.
