---
nrhp_ref: '79002076'
nrhp_refs_all:
- '79002076'
name: Croxton, Thomas, House
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 1002 NW Washington Blvd.
gers_id: 3e14a810-7d8e-4844-aff8-c537251b9307
status: finished
publishable: true
held_reason: null
lon: -123.32554027777779
lat: 42.44807013333334
eave_height_m: 6.4
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002076.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002076.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002076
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
source_script: pipeline/manual/79002076.py
model_file: models/oregon/josephine/models-by-gers/3e14a810-7d8e-4844-aff8-c537251b9307.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.32554027777779
  lat: 42.44807013333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000403ed7add4d45ec00fdcdcf357394540bdbbdfb2d4d45ec0e48409a3593945404cec9051d4d45ec0a3c38da55939454052088959d4d45ec07880272d5c3945408ca438a2d6d45ec000080e1e5c3945404be3bca4d6d45ec06b5ca4f55c394540a4fa7376d7d45ec0591fc5ef5c3945406222ef66d7d45ec0446568e157394540403ed7add4d45ec00fdcdcf357394540
  bbox:
  - -123.3256508
  - 42.4479944
  - -123.3254589
  - 42.4481494
  index_anchor_offset_m: 2.11
---

# 79002076 — Croxton, Thomas, House

1002 NW Washington Blvd., Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `3e14a810-7d8e-4844-aff8-c537251b9307`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002076.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Croxton, Thomas, House (79002076) — Grants Pass**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 42x52ft clapboard, old 1.5st S lateral gable shed porch full front +1889 L 2st gable wrap E/N, E hip porch deck chamfered posts, vergeboard returns, cedar shake, photos S/E
- Model: 2 modelled floors, eave 6.4 m, total 10.8 m, gable roof, principal-facade azimuth 180°
- Root: Overture footprint/GERS `3e14a810-7d8e-4844-aff8-c537251b9307`, footprint area 223 m², queue height 4.763603687286377 m / floors None, match score 79.1 (medium), NRHP point distance 2.5 m
- Bespoke features: porch_front(b,FRONT,0.85,2.0,3.0,5); balconies_front(b,FRONT,2,EAVE,2); chimneys(b,1,TOTAL)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/79002076.py`, render1, render2, `models/oregon/by-gers/3e14a810-7d8e-4844-aff8-c537251b9307/model.gltf`, `models/oregon/by-gers/3e14a810-7d8e-4844-aff8-c537251b9307/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: full-front shed porch + E hip porch deck/balustrade enlarged per Sec7/S-E photos. Regenerated bespoke script (no procedural generator), render3 saved: render3.
