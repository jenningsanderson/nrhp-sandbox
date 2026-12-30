---
nrhp_ref: '76001124'
nrhp_refs_all:
- '76001124'
name: Robbers Roost
state: montana
county: Madison
county_slug: madison
city: Alder
address: 5 mi. N of Alder at MT 387A
gers_id: 1ea34d5c-e23e-411f-9dcf-07ccaef46271
status: held
publishable: false
held_reason: 'Tier B sculpt: footprint 29m2 vs described 50x20ft (93m2) log roadhouse; fragment/wrong,
  held pending rematch.'
lon: null
lat: null
eave_height_m: 5.6
total_height_m: 7.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001124.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001124.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001124
quality:
  verdict: held
  held_reason: 'Tier B sculpt: footprint 29m2 vs described 50x20ft (93m2) log roadhouse; fragment/wrong,
    held pending rematch.'
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: **HELD** — Tier B sculpt: footprint 29m2 vs described 50x20ft
    (93m2) log roadhouse; fragment/wrong, held pending rematch.'
sculpt: sculpt.py
source_script: pipeline/manual/76001124.py
model_file: models/montana/madison/models-by-gers/1ea34d5c-e23e-411f-9dcf-07ccaef46271.gltf
index: models/montana/madison/index.yaml
---

# 76001124 — Robbers Roost

5 mi. N of Alder at MT 387A, Alder, Madison County, Montana.

Status **held** — held: Tier B sculpt: footprint 29m2 vs described 50x20ft (93m2) log roadhouse; fragment/wrong, held pending rematch.. GERS `1ea34d5c-e23e-411f-9dcf-07ccaef46271`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/76001124.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **HELD** — Tier B sculpt: footprint 29m2 vs described 50x20ft (93m2) log roadhouse; fragment/wrong, held pending rematch.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**76001124 Robbers Roost — manual review (Tier B tranche 1/5)**

Verdict: **HELD** — Tier B sculpt: footprint 29m2 vs described 50x20ft (93m2) log roadhouse; fragment/wrong, held pending rematch.
GERS: 1ea34d5c-e23e-411f-9dcf-07ccaef46271 · Alder, Madison County · 5 mi. N of Alder at MT 387A
Sources: nomination Text+Photos PDFs fetched cache-first 2026-12-27 into
`conflation/batch2/cache/76001124-Text.pdf` / `76001124-Photos.pdf` (sequential, 2s
pauses, no 429); pdftotext Section 7 read; photo pages pdftoppm-rendered and viewed.
Photo viewpoint compared: looking north + looking south photos.
URLs: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001124.pdf · https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001124.pdf · https://npgallery.nps.gov/AssetDetail/NRIS/76001124
Script: `pipeline/manual/76001124.py` (bespoke; helpers copied/adapted from
90001204 pattern, no generic generator). Packet:
`models/montana/by-gers/1ea34d5c-e23e-411f-9dcf-07ccaef46271/metadata.json` + `model.gltf` only.
Manifest not edited (coordinator).

Evidence:
- Text: 2-story square-hewn log, approx 50x20ft, porch+2nd-story balcony across front facing SW, barroom/dance hall
- Photos viewed: long log facade with full-width porch and balcony, gable roof, end chimney

Footprint fit: Footprint 7.0x4.2m/29m2 vs nomination approx 50x20ft/93m2: clearly a fragment or wrong building. Model at nomination scale axis-rooted; held pending rematch.
Match: tier B, distance 3.4m, area 29m2, evidence ['3.4m from footprint'].

Iterations (2; independent reviewer to add 3rd):
Render1: viewpoint showed rear, porch/balcony hidden. Render2: AZ changed to front (-v) side + gable fix; full porch/balcony and log stripes read vs photo.
Renders: render1, render2 in this directory.
Note: shared render() is a painter's-algorithm preview; diagonal wall
triangles can cover openings in the PNG that are correctly placed in the
glTF (depth-buffered viewers render them fine).

Remaining gaps:
- Footprint fragment (see mismatch); log chinking/notching simplified to stripes; balcony door/window rhythm inferred from photo

### Independent review (render3) — HELD (unchanged)
Cache text read; 4 photo pages + render2 viewed. Largest: porch/balcony read as dangling posts under flat slabs; chinking invisible; end chimney oversize grey. Fixed: balcony deck + porch floor, sloped roof over balcony, balcony rails+balusters, light chinking stripes, slim brick end chimney, AZ to front facade. Render3 viewed vs looking-north photo: full-width porch/balcony, log stripes, end chimney read. Remaining: 29m2 footprint vs 50x20ft building - held=true unchanged; notching simplified; balcony rhythm inferred.
