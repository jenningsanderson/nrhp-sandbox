---
nrhp_ref: '100011431'
nrhp_refs_all:
- '100011431'
name: Lee-Janouch House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 1202 East Main Street
gers_id: 1b508897-324d-465c-9c75-9eb80ce686d8
status: finished
publishable: true
held_reason: null
lon: -122.8588413181818
lat: 42.327631745454546
eave_height_m: 3.8
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011431.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011431.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011431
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
source_script: pipeline/manual/100011431.py
model_file: models/oregon/jackson/models-by-gers/1b508897-324d-465c-9c75-9eb80ce686d8.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.8588413181818
  lat: 42.327631745454546
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000d5b95807f6b65ec0271994c4ed2945408edce401f6b65ec0781fecb9f1294540f95e8dfdf6b65ec0375e70bcf1294540993f4bfcf6b65ec0b9f4d48ff229454033fed87ff8b65ec03672dd94f229454087fc3383f8b65ec026f9b605f0294540b07be184f8b65ec06e7da2fcee2945407bdb4c85f8b65ec08c683ba6ee29454082cf6adcf6b65ec00feb32a1ee294540178f41ddf6b65ec0e65718c7ed294540d5b95807f6b65ec0271994c4ed294540
  bbox:
  - -122.8589185
  - 42.3275686
  - -122.8587651
  - 42.3277155
  index_anchor_offset_m: 3.5
---

# 100011431 — Lee-Janouch House

1202 East Main Street, Medford, Jackson County, Oregon.

Status **finished**. GERS `1b508897-324d-465c-9c75-9eb80ce686d8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100011431.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100011431 — Lee-Janouch House, Medford**

Verdict: publishable
Source: SUBSTITUTE labelled (NPS nomination not digitized/blank): https://apps.oregon.gov/oregon-newsroom/OR/OPRD/Posts/Post/National-Park-Service-Lists-Lee-Janouch-House-in-Medford-Jackson-County-in-the-National-Register-of-Historic-Places
Evidence: SUBSTITUTE Oregon SHPO NPS Rustic battered stone redwood board batten gables 1.5st basement
Model: eave 3.8m total 6.2m roof gable, rooted in Overture footprint/GERS 1b508897-324d-465c-9c75-9eb80ce686d8, features stonebase,chim1,porch.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/100011431.py; models/oregon/by-gers/1b508897-324d-465c-9c75-9eb80ce686d8/model.gltf + metadata.json; renders render1, render2, render3
