---
nrhp_ref: '79001423'
nrhp_refs_all:
- '79001423'
name: Kohrs, William K., Free Memorial Library
state: montana
county: Powell
county_slug: powell
city: Deer Lodge
address: 5th St. and Missouri Ave.
gers_id: 2e9e17f5-f66b-4aaf-b74d-938fd1d3161f
status: held
publishable: false
held_reason: Footprint 6.5x8.6m (56m2) vs nomination 45x65ft Greek-cross library 34ft high; clearly wrong/partial
  footprint, sculpted scaled but held pending rematch.
lon: null
lat: null
eave_height_m: 4.95
total_height_m: 6.58
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001423.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001423.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001423
quality:
  verdict: held
  held_reason: Footprint 6.5x8.6m (56m2) vs nomination 45x65ft Greek-cross library 34ft high; clearly
    wrong/partial footprint, sculpted scaled but held pending rematch.
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: HELD. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/,
    pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/79001423.py
    rooted in Overture footprint/GERS, no generic generator, no photo textures.'
sculpt: sculpt.py
source_script: pipeline/manual/79001423.py
model_file: models/montana/powell/models-by-gers/2e9e17f5-f66b-4aaf-b74d-938fd1d3161f.gltf
index: models/montana/powell/index.yaml
---

# 79001423 — Kohrs, William K., Free Memorial Library

5th St. and Missouri Ave., Deer Lodge, Powell County, Montana.

Status **held** — held: Footprint 6.5x8.6m (56m2) vs nomination 45x65ft Greek-cross library 34ft high; clearly wrong/partial footprint, sculpted scaled but held pending rematch.. GERS `2e9e17f5-f66b-4aaf-b74d-938fd1d3161f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001423.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: HELD. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/79001423.py rooted in Overture footprint/GERS, no generic generator, no photo textures.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79001423 manual model review**

Verdict: HELD. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/79001423.py rooted in Overture footprint/GERS, no generic generator, no photo textures.

Sandstone library granite basement hip tile roof south portico. Render1 vents floating/north view; fixed vents + south azimuth render2 (column shafts painter-hidden, geometry present). Footprint 56m2 vs text 45x65ft Greek cross: held.

Iterations: 2 (render1 viewed vs nomination photos, largest discrepancies fixed, render2 viewed). Painter-sort artifacts in PNG are renderer, not glTF geometry.

Independent review tranche 2 (reviewer did not sculpt; cache nomination text re-read, photo pages + render2 viewed, largest discrepancies fixed, script rerun arg 3, render3 viewed and iterated): HELD (unchanged). Portico columns now visible paired shafts on bases (prisms were painter-hidden), pediment as gabled prism, door shrunk to raised main floor with transom, steps attached rising to portico (were detached), hip roof lowered/desaturated, vents shrunk to finials, windows wider/shorter. Remaining: footprint far too small vs 45x65ft Greek cross, inscription/skylight simplified. Iterations: 3.
