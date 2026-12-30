---
nrhp_ref: 02001278
nrhp_refs_all:
- 02001278
name: Evangelical Church of Lafayette
state: oregon
county: Yamhill
county_slug: yamhill
city: Lafayette
address: 605 Market St.
gers_id: db1ecc45-39f6-4550-a357-d9e752aada72
status: finished
publishable: true
held_reason: null
lon: -123.11239040000001
lat: 45.2461602
eave_height_m: 5.4
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001278.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001278.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001278
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/02001278.py
model_file: models/oregon/yamhill/models-by-gers/db1ecc45-39f6-4550-a357-d9e752aada72.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.11239040000001
  lat: 45.2461602
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000e6c9350532c75ec063b66455849f464087a757ca32c75ec0a18499b67f9f4640a60ef27a30c75ec018e945ed7e9f46400531d0b52fc75ec0ab967494839f4640e6c9350532c75ec063b66455849f4640
  bbox:
  - -123.112475
  - 45.246061
  - -123.112287
  - 45.246226
  index_anchor_offset_m: 1.94
---

# 02001278 — Evangelical Church of Lafayette

605 Market St., Lafayette, Yamhill County, Oregon.

Status **finished**. GERS `db1ecc45-39f6-4550-a357-d9e752aada72`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02001278.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02001278 — Evangelical Church of Lafayette, Lafayette**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: Queen Anne gable-roofed church,rectangular volume,SE spire/bell tower,horizontal siding+decorative shingling,arched stained-glass windows,E double doors fan transom,fish-scale gable,photo front
Model: eave 5.4 m, total 13.5 m; GERS db1ecc45-39f6-4550-a357-d9e752aada72; Overture footprint area 184 m2, queue height 4.663825988769531, floors None, match score 55.0. Bespoke script pipeline/manual/02001278.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/02001278.py; models/oregon/by-gers/db1ecc45-39f6-4550-a357-d9e752aada72/model.gltf; models/oregon/by-gers/db1ecc45-39f6-4550-a357-d9e752aada72/metadata.json; render1; render2; 02001278-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: slender SE bell tower/spire narrowed and heightened (TOTAL 13.5->14.8) with fish-scale gable band per front photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
