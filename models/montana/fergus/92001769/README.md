---
nrhp_ref: '92001769'
nrhp_refs_all:
- '92001769'
name: House at 813 W. Watson
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 813 W. Watson
gers_id: 4b32daad-76c6-4cfc-9243-c88389333fd0
status: finished
publishable: true
held_reason: null
lon: -109.4302308
lat: 47.0603214
eave_height_m: 4.43
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001769.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001769.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001769
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92001769.py
model_file: models/montana/fergus/models-by-gers/4b32daad-76c6-4cfc-9243-c88389333fd0.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.4302308
  lat: 47.0603214
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000009bfeec478a5b5bc08fde701fb98747401497e315885b5bc07fdb1324b68747403e78edd2865b5bc0d20149d8b7874740ae9d2809895b5bc0e204a6d3ba8747409bfeec478a5b5bc08fde701fb9874740
  bbox:
  - -109.430315
  - 47.060246
  - -109.430104
  - 47.060389
  index_anchor_offset_m: 1.66
---

# 92001769 — House at 813 W. Watson

813 W. Watson, Lewistown, Fergus County, Montana.

Status **finished**. GERS `4b32daad-76c6-4cfc-9243-c88389333fd0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001769.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- single story, roughly coursed stone residence is purely rectangular in plan with the narrow dimension of the rectangle parallel to the street
- hipped roof is of medium-to-steep slope and is covered with T-lock asphalt shingles; single brick chimney penetrates the roof near the back of the south side
- low-slope hip-roofed porch is centered on the entry elevation, supported at the projecting corners by turned wooden columns, raised floor bordered by simple wooden balustrade
- stone walls are constructed of coursed sandstone of varying lengths, pitched faces; stone lintels and sills simple single pieces
- front elevation features a centered entry door flanked by a pair of cottage windows on either side; entry windows feature fixed transom lights
- back porch is engaged on the southeast corner, infilled with T-111, modern hollow door

## Gaps

- FOOTPRINT MISMATCH: plain 14.3x8.2m rectangle excludes front porch and SE back porch; both built proud.
- Photo p.3 (north+west) appears mirror-inconsistent with p.1 (east+north) porch/window arrangement; front assigned NW short edge per narrow-to-street text + p.1 caption. Possible flipped scan or loose cardinal captions - coordinator check.
- Text says centered door/porch; photo shows door ~40% across front, porch covering door+west cottage window - modeled as photographed.
- Separate historic garage (contributing) excluded - not in footprint/GERS. West/rear fenestration partly inferred.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
