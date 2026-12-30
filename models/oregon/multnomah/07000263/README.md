---
nrhp_ref: '07000263'
nrhp_refs_all:
- '07000263'
name: Wilson--Chambers Mortuary
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 430 N. Killingsworth St.
gers_id: 7b306733-7f6e-4b58-8b99-280f59f00914
status: finished
publishable: true
held_reason: null
lon: -122.67080952105262
lat: 45.56242718421053
eave_height_m: 6.8
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000263.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000263.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000263
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint includes wings/additions/garage as noted in evidence; uniform eave is
    massing approximation
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/07000263.py
model_file: models/oregon/multnomah/models-by-gers/7b306733-7f6e-4b58-8b99-280f59f00914.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67080952105262
  lat: 45.56242718421053
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000013000000457af601edaa5ec0f3c1d77c01c846408b3155d5f0aa5ec00b32b89c01c846405badb8ddf0aa5ec0e22e0ca2ffc74640a88c7f9ff1aa5ec0f46beba7ffc746402b2680acf1aa5ec0de358d92fcc74640d225d2ecf0aa5ec0ccf8ad8cfcc746400ee25ef4f0aa5ec080d767cefac746405c994b05f0aa5ec0441bdbc6fac74640cdf56c0cf0aa5ec081af8d1df9c746409287cfe7edaa5ec04bf8ef0bf9c74640212baee0edaa5ec026a60bb1fac7464010da6102edaa5ec0ebe97ea9fac746404b7fe5f7ecaa5ec0a8644a35fdc7464093799a82ebaa5ec084ea8b29fdc74640c3fd367aebaa5ec054eaed2affc746407bd56fcbecaa5ec04ee5fe34ffc74640f23680c8ecaa5ec0b90b83e8ffc74640ec76ac08edaa5ec0e28a30eaffc74640457af601edaa5ec0f3c1d77c01c84640
  bbox:
  - -122.6710006
  - 45.5622878
  - -122.6706224
  - 45.5625492
  index_anchor_offset_m: 1.94
---

# 07000263 — Wilson--Chambers Mortuary

430 N. Killingsworth St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7b306733-7f6e-4b58-8b99-280f59f00914`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000263.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Wilson--Chambers Mortuary (07000263) — Portland**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2st Italian Romanesque brick/terra-cotta low gable ceramic tile semicircular arches blind arcades, N Killingsworth center side-gable projecting arched vestibule, W front gable loggia hip wings, garages S/E in footprint, photo N
- Model: 2 modelled floors, eave 6.8 m, total 10.3 m, gable roof, principal-facade azimuth 0°
- Root: Overture footprint/GERS `7b306733-7f6e-4b58-8b99-280f59f00914`, footprint area 575 m², queue height 4.807279586791992 m / floors None, match score 79.2 (medium), NRHP point distance 2.3 m
- Bespoke features: arch; porch_front(b,FRONT,0.3,1.8,3.6,2); crests(b,FRONT,EAVE,5)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/07000263.py`, render1, render2, `models/oregon/by-gers/7b306733-7f6e-4b58-8b99-280f59f00914/model.gltf`, `models/oregon/by-gers/7b306733-7f6e-4b58-8b99-280f59f00914/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: low tile roof lowered (TOTAL 10.3->8.7), projecting arched vestibule added, crests removed per Sec7/N photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
