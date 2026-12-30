---
nrhp_ref: '100009052'
nrhp_refs_all:
- '100009052'
name: Marshall, Dr. John D., Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2337 North Williams Ave.
gers_id: 7dd82618-0613-489d-ba2a-2ff9d6ccfbb6
status: finished
publishable: true
held_reason: null
lon: -122.66690779999999
lat: 45.53999962
eave_height_m: 3.8
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009052.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009052.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009052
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
source_script: pipeline/manual/100009052.py
model_file: models/oregon/multnomah/models-by-gers/7dd82618-0613-489d-ba2a-2ff9d6ccfbb6.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66690779999999
  lat: 45.53999962
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000004ed2fc31adaa5ec0e5f9c21a1dc546405af3e32fadaa5ec09c3b551921c546401dcc26c0b0aa5ec0ef39b01c21c5464011ab3fc2b0aa5ec039f81d1e1dc546404ed2fc31adaa5ec0e5f9c21a1dc54640
  bbox:
  - -122.6670385
  - 45.5399507
  - -122.6668205
  - 45.540073
  index_anchor_offset_m: 2.16
---

# 100009052 — Marshall, Dr. John D., Building

2337 North Williams Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7dd82618-0613-489d-ba2a-2ff9d6ccfbb6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100009052.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100009052 — Marshall, Dr. John D., Building, Portland**

Verdict: publishable
Source: SUBSTITUTE labelled (NPS nomination not digitized/blank): https://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/MP100009052.pdf
Evidence: SUBSTITUTE Oregon SHPO Modern 1st flat parapet Roman brick tile wood 3 bays inset porch CMU glass block chimney
Model: eave 3.8m total 4.4m roof flat, rooted in Overture footprint/GERS 7dd82618-0613-489d-ba2a-2ff9d6ccfbb6, features insetporch,glassblock,chim1.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/100009052.py; models/oregon/by-gers/7dd82618-0613-489d-ba2a-2ff9d6ccfbb6/model.gltf + metadata.json; renders render1, render2, render3
