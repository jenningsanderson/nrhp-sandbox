---
nrhp_ref: '92001773'
nrhp_refs_all:
- '92001773'
name: House at 324 W. Corcoran
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 324 W. Corcoran
gers_id: 0d44b003-8ec4-4ebf-a9af-73d6f37d4587
status: finished
publishable: true
held_reason: null
lon: -109.43170442857142
lat: 47.068308
eave_height_m: 3.38
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001773.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001773.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001773
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Footprint (OSM via Overture) is a rotated L (u=NE/v=NW); decomposed as main cube
    + SE porch strip over SW two-thirds + SW enclosed-stair strip + NW one-story rear extension. Cube/porch/stair
    split lines are interpretation of text+photos. HEIGHT: Overture ML height 3.38m rejected as impossible
    for two stories + pyramidal roof; eave 6.3m, pyramid 10.4m, finial to ~11.3m by photo proportion.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92001773.py
model_file: models/montana/fergus/models-by-gers/0d44b003-8ec4-4ebf-a9af-73d6f37d4587.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.43170442857142
  lat: 47.068308
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000700000048de3994a15b5bc033ddeba4be884740d7506a2fa25b5bc00a4ad1cabd884740ba85ae44a05b5bc0be141e34bb8847407fa1478c9e5b5bc058e71890bd88474072a59e05a15b5bc02cb81ff0c08847401e17d522a25b5bc0bc783f6ebf88474048de3994a15b5bc033ddeba4be884740
  bbox:
  - -109.431774
  - 47.068213
  - -109.431552
  - 47.068388
  index_anchor_offset_m: 2.75
---

# 92001773 — House at 324 W. Corcoran

324 W. Corcoran, Lewistown, Fergus County, Montana.

Status **finished**. GERS `0d44b003-8ec4-4ebf-a9af-73d6f37d4587`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001773.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- square cubic form of this two-story stone residence is capped with a steeply sloped pyramidal roof
- single hipped roof dormer is centered on the downslope of the roof of the street elevation
- brick chimney protrudes through the roof of the right elevation
- concrete masonry chimney can be seen near the peak of the back slope
- pyramidal roof culminates with an exaggerated finial
- one-story hip-roofed entrance porch that is approximately two-thirds of the width of the two-story mass

## Footprint mismatch

Footprint (OSM via Overture) is a rotated L (u=NE/v=NW); decomposed as main cube + SE porch strip over SW two-thirds + SW enclosed-stair strip + NW one-story rear extension. Cube/porch/stair split lines are interpretation of text+photos. HEIGHT: Overture ML height 3.38m rejected as impossible for two stories + pyramidal roof; eave 6.3m, pyramid 10.4m, finial to ~11.3m by photo proportion.

## Gaps

- Uncoursed stone pattern is a plain stone-course material texture; individual random stones and raised beaded mortar not modeled
- Porch wood-shingle roof shares the dark asphalt roof material (single roof material in writer)
- SW lattice stair addition: diamond lattice approximated with grid strips; exact stair run not photographed
- Rear extension corner-porch detail partly inferred from text; NE photo shows extension massing only
- Trees/picket fence in photos not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
