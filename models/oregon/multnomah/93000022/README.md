---
nrhp_ref: '93000022'
nrhp_refs_all:
- '93000022'
name: Lindquist Apartment House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 711 NE. Randall St.
gers_id: 63129652-7c72-4b11-8459-865053da40b7
status: finished
publishable: true
held_reason: null
lon: -122.638403
lat: 45.52812591428572
eave_height_m: 9.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000022.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000022.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000022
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
source_script: pipeline/manual/93000022.py
model_file: models/oregon/multnomah/models-by-gers/63129652-7c72-4b11-8459-865053da40b7.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.638403
  lat: 45.52812591428572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000019390b7bdaa85ec0e5ae6f719ec346402e217aaddfa85ec08770276c9ac3464042c6ede1dca85ec0a9bb575293c34640d88e988fdaa85ec043d6091e95c346409599d2fadba85ec0354af2b798c346405529e219d9a85ec0f86d88f19ac3464019390b7bdaa85ec0e5ae6f719ec34640
  bbox:
  - -122.6386522
  - 45.5279334
  - -122.6382508
  - 45.5282728
  index_anchor_offset_m: 7.22
---

# 93000022 — Lindquist Apartment House

711 NE. Randall St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `63129652-7c72-4b11-8459-865053da40b7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000022.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000022 — Lindquist Apartment House, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos Spanish Revival 3st red brick L flat parapet corner towers finials quoining arch entry balconette
Model: eave 9.4m total 11.0m roof flat, rooted in Overture footprint/GERS 63129652-7c72-4b11-8459-865053da40b7, features towers,archdoor,quoins.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/93000022.py; models/oregon/by-gers/63129652-7c72-4b11-8459-865053da40b7/model.gltf + metadata.json; renders render1, render2, render3
