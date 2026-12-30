---
nrhp_ref: '78002318'
nrhp_refs_all:
- '78002318'
name: Loeb, Nathan, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 726 NW 22nd Ave.
gers_id: 89904cd1-5480-46dd-819e-8136f5976cf8
status: finished
publishable: true
held_reason: null
lon: -122.69619911176471
lat: 45.5281206
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002318.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002318.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002318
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
source_script: pipeline/manual/78002318.py
model_file: models/oregon/multnomah/models-by-gers/89904cd1-5480-46dd-819e-8136f5976cf8.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69619911176471
  lat: 45.5281206
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001100000035b742588dac5ec0ed97f49c99c34640dbb3f85e8dac5ec04bf619619bc3464016c90d758eac5ec07b7ab6589bc3464076e84f768eac5ec0f853e3a59bc34640aadb341191ac5ec0991d98929bc34640397f130a91ac5ec0cf5037ab99c34640da31bfe490ac5ec064100eac99c34640f1738de090ac5ec0dc18969a98c3464051de228b8fac5ec04154d0a398c34640bd1e4c8a8fac5ec05f6d7b7198c346402806ed7a8eac5ec02fe9de7998c34640f365587b8eac5ec06ad37da598c3464023a875768dac5ec0a68f0aad98c346403bea43728dac5ec0d6a3158497c34640305c678d8bac5ec0b85c589297c346406b18f4948bac5ec0a5d189a999c3464035b742588dac5ec0ed97f49c99c34640
  bbox:
  - -122.6963542
  - 45.5280614
  - -122.6960176
  - 45.5281875
  index_anchor_offset_m: 1.76
---

# 78002318 — Loeb, Nathan, House

726 NW 22nd Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `89904cd1-5480-46dd-819e-8136f5976cf8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002318.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002318 — Loeb, Nathan, House, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos Queen Anne shiplap shingle hip dormer 2st porch balcony slant bays arch windows stained glass
Model: eave 7.2m total 10.4m roof hip, rooted in Overture footprint/GERS 89904cd1-5480-46dd-819e-8136f5976cf8, features porch2,bays,dorm1,archwin.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/78002318.py; models/oregon/by-gers/89904cd1-5480-46dd-819e-8136f5976cf8/model.gltf + metadata.json; renders render1, render2, render3
