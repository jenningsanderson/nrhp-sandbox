---
nrhp_ref: '99000949'
nrhp_refs_all:
- '99000949'
name: Johnson, Charles E., Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 442 NE Russell
gers_id: ac9c9f36-c45d-42bd-87f6-e94668ea4e55
status: finished
publishable: true
held_reason: null
lon: -122.66061563999999
lat: 45.54111778
eave_height_m: 6.8
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000949.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000949.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000949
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
source_script: pipeline/manual/99000949.py
model_file: models/oregon/multnomah/models-by-gers/ac9c9f36-c45d-42bd-87f6-e94668ea4e55.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66061563999999
  lat: 45.54111778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000239eec6646aa5ec0bff2203d45c54640f8b6aa3649aa5ec0bff2203d45c54640f8b6aa3649aa5ec0cd0ea78240c54640239eec6646aa5ec0cd0ea78240c54640239eec6646aa5ec0bff2203d45c54640
  bbox:
  - -122.6607186
  - 45.5410312
  - -122.660547
  - 45.5411755
  index_anchor_offset_m: 2.08
---

# 99000949 — Johnson, Charles E., Building

442 NE Russell, Portland, Multnomah County, Oregon.

Status **finished**. GERS `ac9c9f36-c45d-42bd-87f6-e94668ea4e55`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000949.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000949 — Johnson, Charles E., Building, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos 1912 2st shiplap flat projecting cornice recessed porch box columns storefront west tripartite upper
Model: eave 6.8m total 7.7m roof flat, rooted in Overture footprint/GERS ac9c9f36-c45d-42bd-87f6-e94668ea4e55, features porch,storefront,cornice.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/99000949.py; models/oregon/by-gers/ac9c9f36-c45d-42bd-87f6-e94668ea4e55/model.gltf + metadata.json; renders render1, render2, render3
