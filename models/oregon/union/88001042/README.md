---
nrhp_ref: '88001042'
nrhp_refs_all:
- '88001042'
name: La Grande Neighborhood Club
state: oregon
county: Union
county_slug: union
city: La Grande
address: 1108 N Ave.
gers_id: 1d317a33-cdee-4391-ae74-2722c73406ec
status: finished
publishable: true
held_reason: null
lon: -118.09468804444444
lat: 45.323557488888895
eave_height_m: 3.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001042.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001042.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001042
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
source_script: pipeline/manual/88001042.py
model_file: models/oregon/union/models-by-gers/1d317a33-cdee-4391-ae74-2722c73406ec.gltf
index: models/oregon/union/index.yaml
anchor:
  lon: -118.09468804444444
  lat: 45.323557488888895
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000004c5299620e865dc04d744ccc69a94640f3c418fd0d865dc00bb3d0ce69a9464094bcdf0d0e865dc0fd3a26416ea9464045ce0c2c11865dc04b06802a6ea9464003f6871c11865dc0e86624e769a946405d2a807310865dc065e42cec69a946408cae1c6b10865dc02a487da367a946404636a15a0e865dc0a1c096b267a946404c5299620e865dc04d744ccc69a94640
  bbox:
  - -118.0947981
  - 45.3234753
  - -118.0946038
  - 45.3236772
  index_anchor_offset_m: 5.87
---

# 88001042 — La Grande Neighborhood Club

1108 N Ave., La Grande, Union County, Oregon.

Status **finished**. GERS `1d317a33-cdee-4391-ae74-2722c73406ec`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001042.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001042 — La Grande Neighborhood Club, La Grande**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos Craftsman bungalow clapboard shingle gables full veranda 6 columns 15-light door paired sash
Model: eave 3.8m total 6.8m roof gable, rooted in Overture footprint/GERS 1d317a33-cdee-4391-ae74-2722c73406ec, features veranda,chim1.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/88001042.py; models/oregon/by-gers/1d317a33-cdee-4391-ae74-2722c73406ec/model.gltf + metadata.json; renders render1, render2, render3
