---
nrhp_ref: '05001055'
nrhp_refs_all:
- '05001055'
name: McCracken Brothers Motor Freight Building
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 375 W. 4th St.
gers_id: 3afbfc81-1104-4b68-87eb-5e8faec1ea79
status: finished
publishable: true
held_reason: null
lon: -123.0983343
lat: 44.05584613333333
eave_height_m: 6.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001055.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001055.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001055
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
source_script: pipeline/manual/05001055.py
model_file: models/oregon/lane/models-by-gers/3afbfc81-1104-4b68-87eb-5e8faec1ea79.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.0983343
  lat: 44.05584613333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000010559d7a49c65ec0a3f3d02d2a074640f0b9b8324dc65ec03723394f2b07464085798f334dc65ec01af620a92a074640eab4c93c4dc65ec0a1269fc321074640c75114434dc65ec033f9669b1b0746401c31694249c65ec00475caa31b074640c949175149c65ec050b3f62d29074640106ca68c49c65ec0bbf31f2d2907464010559d7a49c65ec0a3f3d02d2a074640
  bbox:
  - -123.0984657
  - 44.05553
  - -123.0982214
  - 44.0560092
  index_anchor_offset_m: 1.83
---

# 05001055 — McCracken Brothers Motor Freight Building

375 W. 4th St., Eugene, Lane County, Oregon.

Status **finished**. GERS `3afbfc81-1104-4b68-87eb-5e8faec1ea79`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001055.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05001055 — McCracken Brothers Motor Freight Building, Eugene**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos Industrial Deco concrete south inscribed Deco entry pilasters pent sign glass block dock
Model: eave 6.4m total 7.2m roof flat, rooted in Overture footprint/GERS 3afbfc81-1104-4b68-87eb-5e8faec1ea79, features decodoor,signband,glassblock,dock.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/05001055.py; models/oregon/by-gers/3afbfc81-1104-4b68-87eb-5e8faec1ea79/model.gltf + metadata.json; renders render1, render2, render3
