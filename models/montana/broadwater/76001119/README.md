---
nrhp_ref: '76001119'
nrhp_refs_all:
- '76001119'
name: Rankin Ranch
state: montana
county: Broadwater
county_slug: broadwater
city: Avalanche Gulch
address: 2 1/2 mi. NE of the Helena-Diamond City Rd.
gers_id: 1206b7d7-ea35-47f7-9cbd-e9e132f1e761
status: finished
publishable: true
held_reason: null
lon: -111.5696131888889
lat: 46.6294192
eave_height_m: 4.18
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001119.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001119.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001119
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
  footprint_mismatch: 'Moderate: OSM L footprint bar u-10.8..15.2 (26m) x 8.4m plus south leg is longer
    than the text''s 25ft main + similar wing + 30ft ell alone imply; model is footprint-rooted with elongated
    east wing and front porch roof overhanging ~1m beyond north footprint line (text: porch under roof-slope
    overhang).'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/76001119.py
model_file: models/montana/broadwater/models-by-gers/1206b7d7-ea35-47f7-9cbd-e9e132f1e761.gltf
index: models/montana/broadwater/index.yaml
anchor:
  lon: -111.5696131888889
  lat: 46.6294192
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000cc7c073f71e45bc002d9469792504740f3fd79bf76e45bc0b47d7ece935047408e356d1077e45bc039961c1c915047405206b3ae76e45bc01b214d069150474005977d0d77e45bc03a747ade8d5047401e1032da74e45bc02fb253628d504740c482b17474e45bc05781b5c590504740f657d98871e45bc0ce13742090504740cc7c073f71e45bc002d9469792504740
  bbox:
  - -111.5697671
  - 46.6293147
  - -111.569412
  - 46.6295107
  index_anchor_offset_m: 5.18
---

# 76001119 — Rankin Ranch

2 1/2 mi. NE of the Helena-Diamond City Rd., Avalanche Gulch, Broadwater County, Montana.

Status **finished**. GERS `1206b7d7-ea35-47f7-9cbd-e9e132f1e761`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/76001119.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- simple, onestory, gable-roofed, white-painted frame dwelling
- approximately 25-foot-square main block, a similar gable-roofed wing off the right side, a 30-foot-long, gable-roofed ell in the rear
- full-length porch sheltered by the overhang of the roof slope graces the front facade
- supported by four piers of uncoursed fieldstone and partially enclosed by a high, similarly constructed railing
- gallery is fully open and supported by four square, wooden columns
- fieldstone chimneys. One stands just outside the north gable end of the main block

## Footprint mismatch

Moderate: OSM L footprint bar u-10.8..15.2 (26m) x 8.4m plus south leg is longer than the text's 25ft main + similar wing + 30ft ell alone imply; model is footprint-rooted with elongated east wing and front porch roof overhanging ~1m beyond north footprint line (text: porch under roof-slope overhang).

## Gaps

- Footprint bar 26m is longer than text blocks (25ft main + similar wing) suggest; wing elongated to footprint, flagged
- Front orientation (north) inferred from 'Northwest side and front' photo caption + L footprint; compass labels in text not fully reconcilable
- Heights by 1-story proportion (eave 3.2/ridge 5.9/chimney 6.4); ML 4.18/7.38 rejected as too tall
- Enclosed west porch inset within footprint west edge; exact plan not in nomination

## Judge / review summary

_No judge/review summary recorded in index.yaml._
