---
nrhp_ref: '100010337'
nrhp_refs_all:
- '100010337'
name: Malmgren Garage
state: oregon
county: Jackson
county_slug: jackson
city: Talent
address: 111 Talent Avenue
gers_id: 263bf987-f1b3-4319-8c00-e987f2ef167a
status: finished
publishable: true
held_reason: null
lon: -122.78633764000001
lat: 42.24445136
eave_height_m: 4.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010337.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010337.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010337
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
source_script: pipeline/manual/100010337.py
model_file: models/oregon/jackson/models-by-gers/263bf987-f1b3-4319-8c00-e987f2ef167a.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.78633764000001
  lat: 42.24445136
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000006eaded451b25ec091555bfb4c1f4540a41419c256b25ec0221cb3ec491f45402d4377a455b25ec0b8d38cfb451f45408f183db750b25ec0280d350a491f454006eaded451b25ec091555bfb4c1f4540
  bbox:
  - -122.7865453
  - 42.2443232
  - -122.7861765
  - 42.2445368
  index_anchor_offset_m: 3.04
---

# 100010337 — Malmgren Garage

111 Talent Avenue, Talent, Jackson County, Oregon.

Status **finished**. GERS `263bf987-f1b3-4319-8c00-e987f2ef167a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100010337.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100010337 — Malmgren Garage, Talent**

Verdict: publishable
Source: SUBSTITUTE labelled (NPS nomination not digitized/blank): https://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/SG100010337.pdf
Evidence: SUBSTITUTE Oregon SHPO nomination concrete stucco garage metal roof stepped parapet large opening
Model: eave 4.8m total 6.4m roof flat, rooted in Overture footprint/GERS 263bf987-f1b3-4319-8c00-e987f2ef167a, features stepped,garage.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/100010337.py; models/oregon/by-gers/263bf987-f1b3-4319-8c00-e987f2ef167a/model.gltf + metadata.json; renders render1, render2, render3
