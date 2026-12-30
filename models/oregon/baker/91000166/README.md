---
nrhp_ref: '91000166'
nrhp_refs_all:
- '91000166'
name: Antlers Guard Station
state: oregon
county: Baker
county_slug: baker
city: Whitney
address: SE of Whitney, Wallowa--Whitman NF
gers_id: 63c27409-c2be-4e40-9d7d-2278375e7878
status: held
publishable: false
held_reason: HELD footprint 33x37m/847m2 rectangle covers residence+garage+ground between; separate buildings
  merged into one volume
lon: -118.2790464
lat: 44.6336114
eave_height_m: 4.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000166.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000166.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000166
quality:
  verdict: held
  held_reason: HELD footprint 33x37m/847m2 rectangle covers residence+garage+ground between; separate
    buildings merged into one volume
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint 33x37m/847m2 rectangle covers residence+garage+ground between; separate
    buildings merged into one volume
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/91000166.py
model_file: models/oregon/baker/models-by-gers/63c27409-c2be-4e40-9d7d-2278375e7878.gltf
index: models/oregon/baker/index.yaml
---

# 91000166 — Antlers Guard Station

SE of Whitney, Wallowa--Whitman NF, Whitney, Baker County, Oregon.

Status **held** — held: HELD footprint 33x37m/847m2 rectangle covers residence+garage+ground between; separate buildings merged into one volume. GERS `63c27409-c2be-4e40-9d7d-2278375e7878`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000166.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 33x37m/847m2 rectangle covers residence+garage+ground between; separate buildings merged into one volume

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: held | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000166 — Antlers Guard Station, Whitney**

Verdict: held
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 1.5st wood-frame residence shiplap high wood-shingle gable,6/6 sash,gabled porches E/W ends; separate garage in complex,photos garage+residence
Model: eave 4.6 m, total 7.6 m; GERS 63c27409-c2be-4e40-9d7d-2278375e7878; Overture footprint area 855 m2, queue height None, floors 1, match score 73.0. Bespoke script pipeline/manual/91000166.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: HELD footprint 33x37m/847m2 rectangle covers residence+garage+ground between; separate buildings merged into one volume
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/91000166.py; models/oregon/by-gers/63c27409-c2be-4e40-9d7d-2278375e7878/model.gltf; models/oregon/by-gers/63c27409-c2be-4e40-9d7d-2278375e7878/metadata.json; render1; render2; 91000166-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: held confirmed (residence+garage merged in footprint); gable steepened (TOTAL 7.6->9.0) and end porch widened per residence photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD footprint 33x37m/847m2 rectangle covers residence+garage+ground between; separate buildings merged into one volume
