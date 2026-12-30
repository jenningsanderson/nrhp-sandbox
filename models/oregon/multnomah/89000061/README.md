---
nrhp_ref: '89000061'
nrhp_refs_all:
- '89000061'
name: Marshall--Wells Company Warehouse No. 2
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1420 N.W. Lovejoy St.
gers_id: 07f82018-80ea-4008-afd5-d76e0780fdd7
status: finished
publishable: true
held_reason: null
lon: -122.6858559
lat: 45.52972742
eave_height_m: 22.6
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000061.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000061.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000061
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
source_script: pipeline/manual/89000061.py
model_file: models/oregon/multnomah/models-by-gers/07f82018-80ea-4008-afd5-d76e0780fdd7.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6858559
  lat: 45.52972742
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000ab11b00ce0ab5ec00ab2af86d5c346409f6637e9ecab5ec0a5ec3e11d5c346407b905495ecab5ec0f6b292fbc2c34640883bcdb8dfab5ec0c6b82c70c3c34640ab11b00ce0ab5ec00ab2af86d5c34640
  bbox:
  - -122.6863349
  - 45.5293879
  - -122.6855299
  - 45.5299538
  index_anchor_offset_m: 8.65
---

# 89000061 — Marshall--Wells Company Warehouse No. 2

1420 N.W. Lovejoy St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `07f82018-80ea-4008-afd5-d76e0780fdd7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000061.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000061 — Marshall--Wells Company Warehouse No. 2, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos Chicago warehouse 7st concrete full block 16 bays pilasters arch panels cornices NE tower water tower
Model: eave 22.6m total 24.0m roof flat, rooted in Overture footprint/GERS 07f82018-80ea-4008-afd5-d76e0780fdd7, features towerNE,watertower,cornice,archpanels.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/89000061.py; models/oregon/by-gers/07f82018-80ea-4008-afd5-d76e0780fdd7/model.gltf + metadata.json; renders render1, render2, render3
