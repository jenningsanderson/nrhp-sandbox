---
nrhp_ref: '79001399'
nrhp_refs_all:
- '79001399'
name: Adam's, J. C., Stone Barn
state: montana
county: Cascade
county_slug: cascade
city: Sun River
address: NE of Sun River off U.S. 81
gers_id: b22561e9-6e57-4ab8-abe4-cdc0936a7c4d
status: finished
publishable: true
held_reason: null
lon: -111.6871139
lat: 47.540542
eave_height_m: 6.5
total_height_m: 14.77
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001399.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001399.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001399
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture polygon is a merged farm complex (97x62m bbox, 14 pts), not the
    130x40ft (39.6x12.2m) barn. Evidence barn sculpted centred on footprint centroid, long axis E-W (~2deg
    footprint edges), principal facade north (photo caption: from NE looking SW); rest of polygon left
    empty. Do not use polygon as barn footprint.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79001399.py
model_file: models/montana/cascade/models-by-gers/b22561e9-6e57-4ab8-abe4-cdc0936a7c4d.gltf
index: models/montana/cascade/index.yaml
---

# 79001399 — Adam's, J. C., Stone Barn

NE of Sun River off U.S. 81, Sun River, Cascade County, Montana.

Status **finished**. GERS `b22561e9-6e57-4ab8-abe4-cdc0936a7c4d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001399.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The barn measured 130 by 40 feet
- hand-cut blocks of sandstone from a quarry
- built in the shape of an elongated "E"
- large Romanesqued arched opening with voussoir stones
- rectangular hayloft doors, each haveing a transom light of three panes
- partial gable roof that rises into a wathervane tower

## Footprint mismatch

MAJOR: Overture polygon is a merged farm complex (97x62m bbox, 14 pts), not the 130x40ft (39.6x12.2m) barn. Evidence barn sculpted centred on footprint centroid, long axis E-W (~2deg footprint edges), principal facade north (photo caption: from NE looking SW); rest of polygon left empty. Do not use polygon as barn footprint.

## Gaps

- Exact barn position within merged polygon unknown; centred on centroid, orientation from footprint edges + photo caption
- Heights by photo proportion (eave 6.4, ridge 10.8, tower cap 13.7, horse 14.77); no NRHP dimension beyond 130x40ft plan
- Rear (wood) wall fenestration inferred from interior photo; only exterior photo is p.1 NE view + p.7 plaque detail
- Plaque modeled without lettering; ventilator count/position from p.1 (2 visible)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
