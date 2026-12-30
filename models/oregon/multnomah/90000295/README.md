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
lon: -122.6980875
lat: 45.5145914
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
