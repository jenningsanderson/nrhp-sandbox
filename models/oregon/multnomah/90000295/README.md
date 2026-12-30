---
nrhp_ref: '90000295'
nrhp_refs_all:
- '90000295'
name: Wheeler, Cora Bryant, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1841 SW. Montgomery Dr.
gers_id: 8eef3630-502b-40ed-aceb-5518e8b33cb5
status: finished
publishable: true
held_reason: null
lon: -122.69804582972972
lat: 45.51459884594594
eave_height_m: 6.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000295.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000295.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000295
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
source_script: pipeline/manual/90000295.py
model_file: models/oregon/multnomah/models-by-gers/8eef3630-502b-40ed-aceb-5518e8b33cb5.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69804582972972
  lat: 45.51459884594594
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000250000005b5b785eaaac5ec0b7bccd76e0c146405c165d28aaac5ec02d49545ee1c14640f045c549abac5ec0c2c073efe1c1464061d0f874abac5ec0995b6b39e1c14640f5d14e72acac5ec0219b9abae1c14640ddeba4beacac5ec0c927bfa0e0c1464042c81e46adac5ec0a50925dde0c14640548f34b8adac5ec0ffe49425dfc146405a21f653adac5ec0f98381e7dec1464084ceb579adac5ec071164042dec1464042f39430aeac5ec070a076aedec14640b34fb637aeac5ec029081edfdec14640473a0323afac5ec06a53d048dfc14640b2913534afac5ec0f9dfa52fdfc1464094ebb7c0afac5ec093420f6be0c14640c3f6eeeab0ac5ec0a60f5d50dfc14640cf5f8d58b0ac5ec0d0f0660ddec14640461dc29db0ac5ec09406c8e1ddc1464041608a17b0ac5ec09b9b25b7dcc146409402c1d2afac5ec083b57b03ddc146400cf7dbe8adac5ec0b3f798fedbc1464054d44feeadac5ec0d74345e6dbc1464012899d84adac5ec042565cc1dbc14640669e019aadac5ec01348895ddbc14640dea925c2abac5ec0efb95d79dac14640cce20f50abac5ec095deed30dcc14640f6ee8ff7aaac5ec09bb5ca02dcc14640a3d92be2aaac5ec0fa473a5edcc14640975c209caaac5ec0b986be60dcc1464014950d6baaac5ec047270120ddc14640a982f68faaac5ec0e87aec78ddc146409d4a0680aaac5ec0a61595c3ddc14640f67b629daaac5ec01d8eaed2ddc14640a366fe87aaac5ec0b8dcaa35dec14640438cd7bcaaac5ec09a95ed43dec14640cd727e2faaac5ec06fc8505fe0c146405b5b785eaaac5ec0b7bccd76e0c14640
  bbox:
  - -122.6982982
  - 45.5144798
  - -122.6978856
  - 45.5147075
  index_anchor_offset_m: 3.35
---

# 90000295 — Wheeler, Cora Bryant, House

1841 SW. Montgomery Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8eef3630-502b-40ed-aceb-5518e8b33cb5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000295.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Wheeler, Cora Bryant, House (90000295) — Portland**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2st+attic Arts&Crafts asymmetrical intersecting gables steep hip cedar waveform thatch, rough stucco+cedar shingle gray white trim brick/river-stone half-timber, bays/dormers/porches, photos E/S; footprint incl garage salient
- Model: 2 modelled floors, eave 6.6 m, total 12.7 m, hip roof, principal-facade azimuth 90°
- Root: Overture footprint/GERS `8eef3630-502b-40ed-aceb-5518e8b33cb5`, footprint area 435 m², queue height 8.4 m / floors 3, match score 79.3 (medium), NRHP point distance 1.9 m
- Bespoke features: bay_front(b,FRONT,2,EAVE,0.7,3.0); dormers_front(b,FRONT,2,EAVE,TOTAL); porch_front(b,FRONT,0.36,1.9,3.1,3); chimneys(b,2,TOTAL)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/90000295.py`, render1, render2, `models/oregon/by-gers/8eef3630-502b-40ed-aceb-5518e8b33cb5/model.gltf`, `models/oregon/by-gers/8eef3630-502b-40ed-aceb-5518e8b33cb5/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: steep hip roof lowered (TOTAL 12.7->10.4), semi-hexagonal bay/dormers emphasized per Sec7/E photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
