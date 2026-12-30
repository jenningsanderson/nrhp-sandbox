---
nrhp_ref: '82003752'
nrhp_refs_all:
- '82003752'
name: Matlock-Brownfield Building
state: oregon
county: Umatilla
county_slug: umatilla
city: Pendleton
address: 413--425 S. Main St.
gers_id: 0e902952-5252-4d40-a8e1-0963ab69777e
status: finished
publishable: true
held_reason: null
lon: -118.78634466666666
lat: 45.670192799999995
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003752.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003752.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003752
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
source_script: pipeline/manual/82003752.py
model_file: models/oregon/umatilla/models-by-gers/0e902952-5252-4d40-a8e1-0963ab69777e.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -118.78634466666666
  lat: 45.670192799999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000060000008487c4984fb25dc011a62897c6d5464077b92d3652b25dc0e9f3acffced54640a4117d8857b25dc0aa108fc4cbd54640a45934f856b25dc0bcf781f5c9d54640b1df13eb54b25dc0d2c20a5cc3d546408487c4984fb25dc011a62897c6d54640
  bbox:
  - -118.7865926
  - 45.6700244
  - -118.7861082
  - 45.6703796
  index_anchor_offset_m: 2.22
---

# 82003752 — Matlock-Brownfield Building

413--425 S. Main St., Pendleton, Umatilla County, Oregon.

Status **finished**. GERS `0e902952-5252-4d40-a8e1-0963ab69777e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003752.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Matlock-Brownfield Building (82003752) — Pendleton**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2st Italianate brick 90x100ft, 5 shop bays, 11 flat-arch 2nd windows stone lintels, corbeled cornice parapet recessed panels posts, buff/Weston brick, photo Main St facade
- Model: 2 modelled floors, eave 8.6 m, total 9.4 m, flat roof, principal-facade azimuth 270°
- Root: Overture footprint/GERS `0e902952-5252-4d40-a8e1-0963ab69777e`, footprint area 860 m², queue height None m / floors None, match score 79.4 (medium), NRHP point distance 1.8 m
- Bespoke features: storefront; arch; crests(b,FRONT,EAVE,6)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/82003752.py`, render1, render2, `models/oregon/by-gers/0e902952-5252-4d40-a8e1-0963ab69777e/model.gltf`, `models/oregon/by-gers/0e902952-5252-4d40-a8e1-0963ab69777e/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: 100ft facade rhythm tightened toward 11 upper windows/5 shop bays, corbelled cornice band per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
