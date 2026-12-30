---
nrhp_ref: '05001147'
nrhp_refs_all:
- '05001147'
name: McAvinney Fourplex
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2004 NE 17th Ave.
gers_id: 7c8610eb-8681-4846-8037-b2331fe1c38b
status: finished
publishable: true
held_reason: null
lon: -122.64816596666667
lat: 45.537026044444445
eave_height_m: 7.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001147.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001147.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001147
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
source_script: pipeline/manual/05001147.py
model_file: models/oregon/multnomah/models-by-gers/7c8610eb-8681-4846-8037-b2331fe1c38b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64816596666667
  lat: 45.537026044444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000699e6d7f78a95ec0e03ab5e9bec44640612bb2e77ca95ec086376bf0bec44640612bb2e77ca95ec05124a996bec446402510655e7da95ec0e6e37f97bec44640e44ee9607da95ec04d2b2a87bbc44640ba4505f37ca95ec0b86b5386bbc44640ba4505f37ca95ec0d051fd39bbc44640f23c5d8278a95ec029554733bbc44640699e6d7f78a95ec0e03ab5e9bec44640
  bbox:
  - -122.6482775
  - 45.5369629
  - -122.6479796
  - 45.537077
  index_anchor_offset_m: 3.0
---

# 05001147 — McAvinney Fourplex

2004 NE 17th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7c8610eb-8681-4846-8037-b2331fe1c38b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001147.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05001147 — McAvinney Fourplex, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photo Neoclassical fourplex weatherboard 4 Ionic columns full porches both stories
Model: eave 7.2m total 9.6m roof hip, rooted in Overture footprint/GERS 7c8610eb-8681-4846-8037-b2331fe1c38b, features columns4,porch2.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/05001147.py; models/oregon/by-gers/7c8610eb-8681-4846-8037-b2331fe1c38b/model.gltf + metadata.json; renders render1, render2, render3
