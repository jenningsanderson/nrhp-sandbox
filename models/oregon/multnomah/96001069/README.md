---
nrhp_ref: '96001069'
nrhp_refs_all:
- '96001069'
name: Laurelhurst Manor Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3100 S.E. Ankeny St.
gers_id: 1a5c6b81-b791-4a85-87db-34844a7a19ac
status: finished
publishable: true
held_reason: null
lon: -122.63279570000002
lat: 45.521920288888886
eave_height_m: 4.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001069.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001069.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001069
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
source_script: pipeline/manual/96001069.py
model_file: models/oregon/multnomah/models-by-gers/1a5c6b81-b791-4a85-87db-34844a7a19ac.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.63279570000002
  lat: 45.521920288888886
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000dde79daf7ea85ec00fd6ff39ccc2464088c965ed80a85ec0039e0f2accc24640dcdec90281a85ec0caa07f27d2c2464087365bd482a85ec01267ea1ad2c2464064a593b682a85ec0639813b4c9c24640d88cc2e47ca85ec04b8457dcc9c2464031be1e027da85ec0002a0b15d2c24640669d96c47ea85ec047f07508d2c24640dde79daf7ea85ec00fd6ff39ccc24640
  bbox:
  - -122.6329852
  - 45.5217805
  - -122.6326229
  - 45.5220384
  index_anchor_offset_m: 10.65
---

# 96001069 — Laurelhurst Manor Apartments

3100 S.E. Ankeny St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `1a5c6b81-b791-4a85-87db-34844a7a19ac`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001069.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96001069 — Laurelhurst Manor Apartments, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos U apartments brick wings stucco courtyard hip courtyard north sash
Model: eave 4.8m total 7.4m roof hip, rooted in Overture footprint/GERS 1a5c6b81-b791-4a85-87db-34844a7a19ac, features courtyard,brickband.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/96001069.py; models/oregon/by-gers/1a5c6b81-b791-4a85-87db-34844a7a19ac/model.gltf + metadata.json; renders render1, render2, render3
