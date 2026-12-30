---
nrhp_ref: '98000624'
nrhp_refs_all:
- '98000624'
name: Goeller, Fred, House
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: 234 Riverside Dr.
gers_id: a9de8276-07c0-4d43-8071-b90c8250a39c
status: finished
publishable: true
held_reason: null
lon: -121.79137094117647
lat: 42.217488058823534
eave_height_m: 7.0
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000624.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000624.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000624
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
source_script: pipeline/manual/98000624.py
model_file: models/oregon/klamath/models-by-gers/a9de8276-07c0-4d43-8071-b90c8250a39c.gltf
index: models/oregon/klamath/index.yaml
anchor:
  lon: -121.79137094117647
  lat: 42.217488058823534
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001100000034bdc458a6725ec07520eba9d51b4540ab07cc43a6725ec076887fd8d21b4540a67ede54a4725ec0b8770dfad21b45405fb87361a4725ec03a22dfa5d41b45405e9ece15a5725ec06aa67b9dd41b454017d86322a5725ec0bcccb051d61b4540d04543c6a3725ec05dc47762d61b4540a0c1a6cea3725ec0cd0358e4d71b45409413ed2aa4725ec0fd87f4dbd71b45404d4d8237a4725ec073840ce4d91b454010cd3cb9a6725ec061191bbad91b45404051d9b0a6725ec0388600e0d81b4540f870c971a7725ec0670a9dd7d81b454027f56569a7725ec01ba19fa9d71b45404bb1a371a8725ec07aa9d898d71b454092770e65a8725ec004adc090d51b454034bdc458a6725ec07520eba9d51b4540
  bbox:
  - -121.791531
  - 42.217372
  - -121.791246
  - 42.217587
  index_anchor_offset_m: 3.24
---

# 98000624 — Goeller, Fred, House

234 Riverside Dr., Klamath Falls, Klamath County, Oregon.

Status **finished**. GERS `a9de8276-07c0-4d43-8071-b90c8250a39c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000624.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Goeller, Fred, House (98000624) — Klamath Falls**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: Queen Anne-Eastlake vertical clapboard gingerbread spindle fretwork, steep 12/12 roof 4 dormers 2 small gables octagonal turret, E front double-flue chimney, wrap porches balconies, photo E front
- Model: 2 modelled floors, eave 7.0 m, total 11.5 m, gable roof, principal-facade azimuth 90°
- Root: Overture footprint/GERS `a9de8276-07c0-4d43-8071-b90c8250a39c`, footprint area 330 m², queue height 5.407979488372803 m / floors None, match score 79.1 (medium), NRHP point distance 2.6 m
- Bespoke features: tower_corner(b,FRONT,1,3.4,9.6,3.4,mat='wall',octagon=True); porch_front(b,FRONT,0.8,2.2,3.3,6); balconies_front(b,FRONT,2,EAVE,3); dormers_front(b,FRONT,2,EAVE,TOTAL); chimneys(b,1,TOTAL)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/98000624.py`, render1, render2, `models/oregon/by-gers/a9de8276-07c0-4d43-8071-b90c8250a39c/model.gltf`, `models/oregon/by-gers/a9de8276-07c0-4d43-8071-b90c8250a39c/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: octagonal turret moved/enlarged to front, wrap porch balconies emphasized per Sec7/E photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
