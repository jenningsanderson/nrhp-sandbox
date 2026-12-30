---
nrhp_ref: '80003327'
nrhp_refs_all:
- '80003327'
name: Prospect Hotel
state: oregon
county: Jackson
county_slug: jackson
city: Prospect
address: 39 Mill Creek Dr.
gers_id: 7bb10d92-e21c-49bf-9b78-2441195217b7
status: held
publishable: false
held_reason: HELD footprint rectangle 35.6x8.8m contradicts nomination 34x50ft L-plan+veranda+rear shed;
  long narrow polygon is wrong/merged building
lon: -122.487919
lat: 42.7508333
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003327.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003327.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003327
quality:
  verdict: held
  held_reason: HELD footprint rectangle 35.6x8.8m contradicts nomination 34x50ft L-plan+veranda+rear shed;
    long narrow polygon is wrong/merged building
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint rectangle 35.6x8.8m contradicts nomination 34x50ft L-plan+veranda+rear
    shed; long narrow polygon is wrong/merged building
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held — HELD footprint rectangle 35.6x8.8m contradicts nomination
    34x50ft L-plan+veranda+rear shed; long narrow polygon is wrong/merged building | Verdict: held confirmed.
    Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.'
sculpt: sculpt.py
source_script: pipeline/manual/80003327.py
model_file: models/oregon/jackson/models-by-gers/7bb10d92-e21c-49bf-9b78-2441195217b7.gltf
index: models/oregon/jackson/index.yaml
---

# 80003327 — Prospect Hotel

39 Mill Creek Dr., Prospect, Jackson County, Oregon.

Status **held** — held: HELD footprint rectangle 35.6x8.8m contradicts nomination 34x50ft L-plan+veranda+rear shed; long narrow polygon is wrong/merged building. GERS `7bb10d92-e21c-49bf-9b78-2441195217b7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003327.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint rectangle 35.6x8.8m contradicts nomination 34x50ft L-plan+veranda+rear shed; long narrow polygon is wrong/merged building

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: held — HELD footprint rectangle 35.6x8.8m contradicts nomination 34x50ft L-plan+veranda+rear shed; long narrow polygon is wrong/merged building | Verdict: held confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003327 — Prospect Hotel, Prospect**

Verdict: held — HELD footprint rectangle 35.6x8.8m contradicts nomination 34x50ft L-plan+veranda+rear shed; long narrow polygon is wrong/merged building
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st L-plan frame channel/lap siding several gables,34ft front 50ft side,wide veranda E/N/S,rear shed addition,4/4 windows W front,photo historic W
Model: eave 6.4 m, total 9.8 m; GERS 7bb10d92-e21c-49bf-9b78-2441195217b7; Overture footprint area 314 m2, queue height None, floors None, match score 55.0. Bespoke features in script: porch_front(b,FRONT,0.9,2.4,3.1,6);chimneys(b,1,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/80003327.py; models/oregon/by-gers/7bb10d92-e21c-49bf-9b78-2441195217b7/model.gltf; models/oregon/by-gers/7bb10d92-e21c-49bf-9b78-2441195217b7/metadata.json; render1; render2; 80003327-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: held confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: held confirmed (35.6x8.8m rectangle contradicts 34x50ft L-plan); veranda widened/deepened with upper balcony. Script pipeline/manual/80003327.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
Held reason retained: HELD footprint rectangle 35.6x8.8m contradicts nomination 34x50ft L-plan+veranda+rear shed; long narrow polygon is wrong/merged building
