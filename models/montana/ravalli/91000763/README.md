---
nrhp_ref: '91000763'
nrhp_refs_all:
- '91000763'
name: Stevensville Mercantile Company Oil Storage Building
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 300 Mission St.
gers_id: 0319b817-ef6e-4731-b845-367436ef4bdc
status: held
publishable: false
held_reason: 'Independent review tranche 4: footprint 160m2 is ~2.5x the diminutive rubble-stone building
  documented/photographed (~9.6x6.6m); oversize/merged ML polygon cannot root size/siting. Held pending
  rematch.'
lon: -114.09628844199995
lat: 46.50995917900008
eave_height_m: 3.4
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000763.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000763.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000763
quality:
  verdict: held
  held_reason: 'Independent review tranche 4: footprint 160m2 is ~2.5x the diminutive rubble-stone building
    documented/photographed (~9.6x6.6m); oversize/merged ML polygon cannot root size/siting. Held pending
    rematch.'
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: 'HELD independent review: footprint 160m2 ML polygon ~2.5x diminutive stone building
    in text/photo (modeled 9.6x6.6m=63m2); oversize/merged polygon cannot root size/siting - rematch required'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000763.py
model_file: models/montana/ravalli/models-by-gers/0319b817-ef6e-4731-b845-367436ef4bdc.gltf
index: models/montana/ravalli/index.yaml
---

# 91000763 — Stevensville Mercantile Company Oil Storage Building

300 Mission St., Stevensville, Ravalli County, Montana.

Status **held** — held: Independent review tranche 4: footprint 160m2 is ~2.5x the diminutive rubble-stone building documented/photographed (~9.6x6.6m); oversize/merged ML polygon cannot root size/siting. Held pending rematch.. GERS `0319b817-ef6e-4731-b845-367436ef4bdc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000763.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD independent review: footprint 160m2 ML polygon ~2.5x diminutive stone building in text/photo (modeled 9.6x6.6m=63m2); oversize/merged polygon cannot root size/siting - rematch required

## Gaps

- Individual rubble stones suggested by coursing blocks, not surveyed
- No windows modeled anywhere, per text
- HELD for rematch: 160m2 footprint vs ~63m2 modeled building; do not publish as sited

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000763 Stevensville Mercantile Company Oil Storage Building — manual review**

- GERS: `0319b817-ef6e-4731-b845-367436ef4bdc`  City: Stevensville  Address: 300 Mission St.
- Script: `pipeline/manual/91000763.py`  Model: `models/montana/by-gers/0319b817-ef6e-4731-b845-367436ef4bdc/model.gltf` (189509 bytes, 1278 tris, eave 3.65m total 6.15m)
- Sources viewed: nomination Text PDF Section 7/description (pdftotext, cache `conflation/batch2/cache/91000763-Text.pdf`) + Photos PDF pages rendered and viewed (cache `conflation/batch2/cache/91000763-Photos.pdf`; Photos PDF p.1 north+west (p.2 caption)). No text-only/substitute: both PDFs fetched 200, cache-first sequential.
- Renders: render1, render2 in ``; iterations=2.
- Held: False (publishable)

### Evidence
- Text: 1st rectangular gabled random-course rubble stone thick walls, no openings except diagonally slatted door center north, wood-shingle roof, clapboard gable end
- Photo N/W viewed: stone walls, steep gable, clapboard gable, single north door, no windows

### Iteration (render vs photo)
Render1 floating shingle-course stripes removed, door hidden; render2 az185 north: rubble coursing, single slatted door, no windows, clapboard gable vs N/W photo. Size mismatch labeled.
Render2 viewed and compared with nomination photo(s); largest discrepancies fixed above. Remaining differences are simplification, not massing.

### Footprint / mismatch
Footprint 160m2 ML polygon larger than 'diminutive/small' text+photo proportions; composed 13.6x9.6m inside envelope - size uncertain, location/address match defensible, not clearly wrong building

### Gaps / inference (labeled)
- Individual rubble stones suggested by coursing blocks, not surveyed
- No windows modeled anywhere, per text
- Height: 1st stone gable from text/photo; Overture height 5.05m between eave and ridge, ridge estimated from photo pitch

### Independent review tranche 4 (2026-12-27, reviewer did not sculpt)

- Verdict: **held** — HELD, held=true in metadata, do not publish as sited; cache text read (`conflation/batch2/cache/91000763-Text.pdf`), photos + render2 viewed, script/metadata challenged.
- Footprint fit: 160m2 polygon vs diminutive/small text + photo proportions (~63m2): clearly oversize/merged, HELD
- Largest discrepancies fixed: Shrunk to diminutive 9.6x6.6m, steepened gable, stone coursing all walls, dark clapboard gable ends; HELD: footprint oversize vs text/photo, held=true pending rematch.
- Render3: render3 (az185, z-buffer via _independent_review_helpers.render_z; viewed and iterated — painter render hid columns/panels, prism segment bug fixed in _t4_helpers).
- Remaining gaps: HELD for rematch: 160m2 footprint vs ~63m2 modeled building; do not publish as sited.
- Output: model.gltf 237900 bytes, 1614 tris, eave 3.4m total 6.0m; metadata iterations=3, independentReview+gaps recorded, heldReason recorded.
