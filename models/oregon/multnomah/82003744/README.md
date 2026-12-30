---
nrhp_ref: '82003744'
nrhp_refs_all:
- '82003744'
name: Meier and Frank Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 621 SW 5th Ave.
gers_id: 24424ee2-cac7-4153-8bfd-81967940876e
status: finished
publishable: true
held_reason: null
lon: -122.67797288
lat: 45.51934746
eave_height_m: 57.0
total_height_m: 63.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003744.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003744.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003744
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
source_script: pipeline/manual/82003744.py
model_file: models/oregon/multnomah/models-by-gers/24424ee2-cac7-4153-8bfd-81967940876e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67797288
  lat: 45.51934746
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000a2f1441067ab5ec010a49c7983c246402e6c729d6bab5ec043098e2672c246407041b62c5fab5ec052fd39bb6bc2464019671d9f5aab5ec01f98480e7dc24640a2f1441067ab5ec010a49c7983c24640
  bbox:
  - -122.6784433
  - 45.5189127
  - -122.6774061
  - 45.5196373
  index_anchor_offset_m: 8.85
---

# 82003744 — Meier and Frank Building

621 SW 5th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `24424ee2-cac7-4153-8bfd-81967940876e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003744.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003744 — Meier and Frank Building, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos Meier Frank 15st white terra cotta full block 9 10 bays display partial upper setback
Model: eave 57.0m total 63.0m roof flat, rooted in Overture footprint/GERS 24424ee2-cac7-4153-8bfd-81967940876e, features grid,cornice,setback.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/82003744.py; models/oregon/by-gers/24424ee2-cac7-4153-8bfd-81967940876e/model.gltf + metadata.json; renders render1, render2, render3
