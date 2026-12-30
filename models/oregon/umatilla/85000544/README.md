---
nrhp_ref: '85000544'
nrhp_refs_all:
- '85000544'
name: US Post Office and Courthouse
state: oregon
county: Umatilla
county_slug: umatilla
city: Pendleton
address: 104 SW Dorian Ave.
gers_id: 4125536a-cb8b-4b8d-b2c1-ccbaf5b4f0da
status: held
publishable: false
held_reason: 'HELD independent review: footprint 48x48m/1372m2 merges 3-story main block with 1962 single-story
  wings; uniform 13.5m extrusion misrepresents plan/height - rematch/split'
lon: -118.788111
lat: 45.6710134
eave_height_m: 13.5
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000544.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000544.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000544
quality:
  verdict: held
  held_reason: 'HELD independent review: footprint 48x48m/1372m2 merges 3-story main block with 1962 single-story
    wings; uniform 13.5m extrusion misrepresents plan/height - rematch/split'
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'HELD independent review: footprint 48x48m/1372m2 merges 3-story main block with
    1962 single-story wings; uniform 13.5m extrusion misrepresents plan/height - rematch/split'
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: held (DEMOTED from publishable)'
sculpt: sculpt.py
source_script: pipeline/manual/85000544.py
model_file: models/oregon/umatilla/models-by-gers/4125536a-cb8b-4b8d-b2c1-ccbaf5b4f0da.gltf
index: models/oregon/umatilla/index.yaml
---

# 85000544 — US Post Office and Courthouse

104 SW Dorian Ave., Pendleton, Umatilla County, Oregon.

Status **held** — held: HELD independent review: footprint 48x48m/1372m2 merges 3-story main block with 1962 single-story wings; uniform 13.5m extrusion misrepresents plan/height - rematch/split. GERS `4125536a-cb8b-4b8d-b2c1-ccbaf5b4f0da`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000544.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD independent review: footprint 48x48m/1372m2 merges 3-story main block with 1962 single-story wings; uniform 13.5m extrusion misrepresents plan/height - rematch/split

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: held (DEMOTED from publishable)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85000544 — US Post Office and Courthouse, Pendleton**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 3st Second Renaissance Revival red brick,7-bay N facade,rusticated 1st,pilasters 2nd/3rd,arched French windows,sandstone parapet/balustrade,flat roof,1962 1st wings in footprint modelled at main height (mismatch noted)
Model: eave 13.5 m, total 14.2 m; GERS 4125536a-cb8b-4b8d-b2c1-ccbaf5b4f0da; Overture footprint area 1385 m2, queue height 7.314955711364746, floors None, match score 75.0. Bespoke script pipeline/manual/85000544.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/85000544.py; models/oregon/by-gers/4125536a-cb8b-4b8d-b2c1-ccbaf5b4f0da/model.gltf; models/oregon/by-gers/4125536a-cb8b-4b8d-b2c1-ccbaf5b4f0da/metadata.json; render1; render2; 85000544-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held (DEMOTED from publishable)
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: DEMOTED held: footprint 48x48m/1372m2 merges 3st main block with 1962 1st wings, uniform 13.5m extrusion misrepresents wing height; added sandstone balustrade parapet band per N facade photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD independent review: footprint 48x48m/1372m2 merges 3-story main block with 1962 single-story wings; uniform 13.5m extrusion misrepresents plan/height - rematch/split
