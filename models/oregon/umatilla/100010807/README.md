---
nrhp_ref: '100010807'
nrhp_refs_all:
- '100010807'
name: J.L. Elam Bank
state: oregon
county: Umatilla
county_slug: umatilla
city: Milton-Freewater
address: 601 N. Main Street
gers_id: 080de060-a8c7-4f6b-a1a1-6473a844b6f7
status: finished
publishable: true
held_reason: null
lon: -118.3976253
lat: 45.94215328
eave_height_m: 4.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010807.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010807.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010807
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
source_script: pipeline/manual/100010807.py
model_file: models/oregon/umatilla/models-by-gers/080de060-a8c7-4f6b-a1a1-6473a844b6f7.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -118.3976253
  lat: 45.94215328
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000852c66df70995dc06486d73f99f84640ee2cd56075995dc0882ea86f99f846404747286c75995dc0897c975297f84640a8a624eb70995dc065d4c62297f84640852c66df70995dc06486d73f99f84640
  bbox:
  - -118.3977919
  - 45.9421123
  - -118.3975142
  - 45.9421825
  index_anchor_offset_m: 2.25
---

# 100010807 — J.L. Elam Bank

601 N. Main Street, Milton-Freewater, Umatilla County, Oregon.

Status **finished**. GERS `080de060-a8c7-4f6b-a1a1-6473a844b6f7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100010807.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100010807 — J.L. Elam Bank, Milton-Freewater**

Verdict: publishable
Source: SUBSTITUTE labelled (NPS nomination not digitized/blank): https://apps.oregon.gov/oregon-newsroom/OR/OPRD/Posts/Post/National-Park-Service-Lists-JL-Elam-Bank-in-Milton-Freewater-Umatilla-County-in-the-National-Register-of-Historic-Places
Evidence: SUBSTITUTE Oregon SHPO Classical Revival 1st concrete block flat balustrade parapet flat-arch lintels symmetrical column entrance entablature
Model: eave 4.4m total 5.2m roof flat, rooted in Overture footprint/GERS 080de060-a8c7-4f6b-a1a1-6473a844b6f7, features columns4,balustrade,entablature.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/100010807.py; models/oregon/by-gers/080de060-a8c7-4f6b-a1a1-6473a844b6f7/model.gltf + metadata.json; renders render1, render2, render3
