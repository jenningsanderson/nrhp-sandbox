---
nrhp_ref: 07000843
nrhp_refs_all:
- 07000843
name: Tarpley, Louis and Bessie, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2520 NW Westover Rd.
gers_id: b525900b-f47e-437a-b7ae-df632563bdd6
status: finished
publishable: true
held_reason: null
lon: -122.7035592
lat: 45.528562522222224
eave_height_m: 6.8
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000843.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000843.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000843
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
source_script: pipeline/manual/07000843.py
model_file: models/oregon/multnomah/models-by-gers/b525900b-f47e-437a-b7ae-df632563bdd6.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.7035592
  lat: 45.528562522222224
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000038cf222507ad5ec098906a33a9c346404a7f2f8507ad5ec032699d02aac34640ba313d6109ad5ec062c55f49a8c346406d2700b507ad5ec04da9a67fa4c3464033fe7dc605ad5ec070c108d0a5c3464020a7f97406ad5ec06383e04ca7c346401b18d41206ad5ec01b47acc5a7c34640741882d206ad5ec0c13d2a59a9c3464038cf222507ad5ec098906a33a9c34640
  bbox:
  - -122.7036975
  - 45.5284576
  - -122.7034775
  - 45.5286258
  index_anchor_offset_m: 4.81
---

# 07000843 — Tarpley, Louis and Bessie, House

2520 NW Westover Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `b525900b-f47e-437a-b7ae-df632563bdd6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000843.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Tarpley, Louis and Bessie, House (07000843) — Portland**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2.5st Tudor Revival faces E symmetrical, shingle 1st cantilevered stucco half-timber upper, central 1.5st porch paneled posts, leaded double-hung, 2 brick chimneys, photos E front
- Model: 2 modelled floors, eave 6.8 m, total 12.3 m, gable roof, principal-facade azimuth 90°
- Root: Overture footprint/GERS `b525900b-f47e-437a-b7ae-df632563bdd6`, footprint area 177 m², queue height 6.5 m / floors 2, match score 79.3 (medium), NRHP point distance 1.9 m
- Bespoke features: porch_front(b,FRONT,0.48,2.0,4.6,4); band(b,3.3,3.55,'trim',0.14); dormers_front(b,FRONT,2,EAVE,TOTAL); chimneys(b,2,TOTAL)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/07000843.py`, render1, render2, `models/oregon/by-gers/b525900b-f47e-437a-b7ae-df632563bdd6/model.gltf`, `models/oregon/by-gers/b525900b-f47e-437a-b7ae-df632563bdd6/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: twin front half-timbered gables + central 1.5st porch added per Sec7/E photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
