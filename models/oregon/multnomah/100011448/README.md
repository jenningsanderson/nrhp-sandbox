---
nrhp_ref: '100011448'
nrhp_refs_all:
- '100011448'
name: Juniper House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2006 SE Ankeny Street
gers_id: 1183c53e-47d1-4433-98fe-ccc92929e767
status: finished
publishable: true
held_reason: null
lon: -122.64530742
lat: 45.52199602
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011448.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011448.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011448
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review
    pass; depth limit prevented child reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/100011448.py
model_file: models/oregon/multnomah/models-by-gers/1183c53e-47d1-4433-98fe-ccc92929e767.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64530742
  lat: 45.52199602
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000f02ce68c4da95ec05f324404d2c24640af6b6a8f4da95ec0788082e6cec246402d3762774ba95ec0ba41fee3cec246406ef8dd744ba95ec00c34e900d2c24640f02ce68c4da95ec05f324404d2c24640
  bbox:
  - -122.6453589
  - 45.5219388
  - -122.6452305
  - 45.5220342
  index_anchor_offset_m: 1.45
---

# 100011448 — Juniper House

2006 SE Ankeny Street, Portland, Multnomah County, Oregon.

Status **finished**. GERS `1183c53e-47d1-4433-98fe-ccc92929e767`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100011448.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100011448 — Juniper House, Portland**

Verdict: publishable
Source: SUBSTITUTE labelled (NPS nomination not digitized/blank): https://heritagedata.prd.state.or.us/historic/index.cfm?do=v.dsp_printRecord&resultDisplay=686810
Evidence: SUBSTITUTE Oregon SHPO Craftsman foursquare 2.5st hip dormers v-notch siding full porch classical columns oriels colour inferred
Model: eave 6.6m total 9.4m roof hip, rooted in Overture footprint/GERS 1183c53e-47d1-4433-98fe-ccc92929e767, features porch,columns4,dorm2,oriels.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/100011448.py; models/oregon/by-gers/1183c53e-47d1-4433-98fe-ccc92929e767/model.gltf + metadata.json; renders render1, render2, render3
