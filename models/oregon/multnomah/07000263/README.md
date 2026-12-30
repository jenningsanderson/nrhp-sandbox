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
lon: -122.6708112
lat: 45.5624447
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
