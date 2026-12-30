---
nrhp_ref: '87001493'
nrhp_refs_all:
- '87001493'
name: Ormonde Apartment Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2046--2048 NW Flanders
gers_id: 66478de6-d6c5-48e3-b8f6-40257bf70380
status: finished
publishable: true
held_reason: null
lon: -122.6933846
lat: 45.525448
eave_height_m: 10.2
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001493.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001493.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001493
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87001493.py
model_file: models/oregon/multnomah/models-by-gers/66478de6-d6c5-48e3-b8f6-40257bf70380.gltf
index: models/oregon/multnomah/index.yaml
---

# 87001493 — Ormonde Apartment Building

2046--2048 NW Flanders, Portland, Multnomah County, Oregon.

Status **finished**. GERS `66478de6-d6c5-48e3-b8f6-40257bf70380`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001493.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Ormonde Apartment Building (87001493) — Portland**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 3st+basement Colonial Revival shiplap hip, N 3-bay, central colossal Corinthian portico bracketed pediment porthole, recessed porches, full-height side bays, ashlar basement, photo N elevation
- Model: 3 modelled floors, eave 10.2 m, total 13.4 m, hip roof, principal-facade azimuth 0°
- Root: Overture footprint/GERS `66478de6-d6c5-48e3-b8f6-40257bf70380`, footprint area 496 m², queue height 8.183170318603516 m / floors None, match score 79.5 (medium), NRHP point distance 1.3 m
- Bespoke features: columns_front(b,FRONT,4,9.6,1.7,0.34); pediment_front(b,FRONT,9.6,11.4,0.42,1.7); bay_front(b,FRONT,3,EAVE,0.14,2.6); bay_front(b,FRONT,3,EAVE,0.86,2.6); band(b,0,1.1,'stone',0.12)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/87001493.py`, render1, render2, `models/oregon/by-gers/66478de6-d6c5-48e3-b8f6-40257bf70380/model.gltf`, `models/oregon/by-gers/66478de6-d6c5-48e3-b8f6-40257bf70380/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: colossal N portico raised to full eave with bracketed pediment at roofline per Sec7/photo1. Regenerated bespoke script (no procedural generator), render3 saved: render3.
