---
nrhp_ref: '05001150'
nrhp_refs_all:
- '05001150'
name: Pipes Family House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3045 N. E. 9th Ave.
gers_id: 05e3d5c2-41a2-4b7a-aabc-b45e5824aa70
status: finished
publishable: true
held_reason: null
lon: -122.6569072
lat: 45.5449792
eave_height_m: 7.0
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001150.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001150.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001150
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
source_script: pipeline/manual/05001150.py
model_file: models/oregon/multnomah/models-by-gers/05e3d5c2-41a2-4b7a-aabc-b45e5824aa70.gltf
index: models/oregon/multnomah/index.yaml
---

# 05001150 — Pipes Family House

3045 N. E. 9th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `05e3d5c2-41a2-4b7a-aabc-b45e5824aa70`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001150.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Pipes Family House (05001150) — Portland**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2.5st Arts&Crafts rough stucco 1st shingle upper hip main, E front cross-gable parapeted triangular dormer, pergola entrance SE recessed arched porch, S additions, photos E/S
- Model: 2 modelled floors, eave 7.0 m, total 12.2 m, hip roof, principal-facade azimuth 90°
- Root: Overture footprint/GERS `05e3d5c2-41a2-4b7a-aabc-b45e5824aa70`, footprint area 274 m², queue height 10.6 m / floors 2, match score 79.2 (medium), NRHP point distance 2.3 m
- Bespoke features: porch_front(b,FRONT,0.4,1.9,3.2,3); dormers_front(b,FRONT,1,EAVE,TOTAL); bay_front(b,FRONT,2,EAVE,0.82,2.6); chimneys(b,1,TOTAL)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/05001150.py`, render1, render2, `models/oregon/by-gers/05e3d5c2-41a2-4b7a-aabc-b45e5824aa70/model.gltf`, `models/oregon/by-gers/05e3d5c2-41a2-4b7a-aabc-b45e5824aa70/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: front cross-gable + pergola entrance enlarged, stucco/shingle belt per Sec7/E photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
