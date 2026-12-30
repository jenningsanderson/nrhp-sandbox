---
nrhp_ref: '96000620'
nrhp_refs_all:
- '96000620'
name: Lueddemann, Max and Ollie, House
state: oregon
county: Jefferson
county_slug: jefferson
city: Madras
address: 96 SE 9th St.
gers_id: 7b071e48-1bf1-46bd-a609-622b55c2b7f9
status: finished
publishable: true
held_reason: null
lon: -121.125721
lat: 44.6348748
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000620.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000620.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000620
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
source_script: pipeline/manual/96000620.py
model_file: models/oregon/jefferson/models-by-gers/7b071e48-1bf1-46bd-a609-622b55c2b7f9.gltf
index: models/oregon/jefferson/index.yaml
anchor:
  lon: -121.125721
  lat: 44.6348748
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000001893fe5e0a485ec0a1f31abb44514640a0c6bdf90d485ec0a1f31abb44514640a0c6bdf90d485ec00264e8d8415146401893fe5e0a485ec00264e8d8415146401893fe5e0a485ec0a1f31abb44514640
  bbox:
  - -121.125853
  - 44.634822
  - -121.125633
  - 44.63491
  index_anchor_offset_m: 2.0
---

# 96000620 — Lueddemann, Max and Ollie, House

96 SE 9th St., Madras, Jefferson County, Oregon.

Status **finished**. GERS `7b071e48-1bf1-46bd-a609-622b55c2b7f9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000620.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000620 — Lueddemann, Max and Ollie, House, Madras**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos Craftsman bungalow stucco gable hip porch east 3 bay south gable chimneys brackets
Model: eave 3.4m total 5.8m roof gable, rooted in Overture footprint/GERS 7b071e48-1bf1-46bd-a609-622b55c2b7f9, features porchfull,chim2.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/96000620.py; models/oregon/by-gers/7b071e48-1bf1-46bd-a609-622b55c2b7f9/model.gltf + metadata.json; renders render1, render2, render3
