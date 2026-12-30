---
nrhp_ref: '92001776'
nrhp_refs_all:
- '92001776'
name: Northern Pacific Railroad Depot--Fromberg
state: montana
county: Carbon
county_slug: carbon
city: Fromberg
address: Jct. of US 310 and River St.
gers_id: eb72ad93-ac22-4a30-931e-8f7756137f48
status: finished
publishable: true
held_reason: null
lon: -108.90632678
lat: 45.39203466
eave_height_m: 3.16
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001776.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001776.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001776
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
  footprint_mismatch: 'Minor: Microsoft ML footprint 20.7x7.65m used as-is; square west bay and west platform
    project beyond footprint as in photos/text.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92001776.py
model_file: models/montana/carbon/models-by-gers/eb72ad93-ac22-4a30-931e-8f7756137f48.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.90632678
  lat: 45.39203466
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000500000076ffb341013a5bc0c9e4d4ce30b24640465ed6c4023a5bc04904f40c2bb246400bbf8a42013a5bc0562877442ab246403c6068bfff395bc0d608580630b2464076ffb341013a5bc0c9e4d4ce30b24640
  bbox:
  - -108.906419
  - 45.3919149
  - -108.9062346
  - 45.3921145
  index_anchor_offset_m: 2.21
---

# 92001776 — Northern Pacific Railroad Depot--Fromberg

Jct. of US 310 and River St., Fromberg, Carbon County, Montana.

Status **finished**. GERS `eb72ad93-ac22-4a30-931e-8f7756137f48`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001776.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- constructed in 1899 from standardized plans developed by the Northern Pacific for its fourth class combination station
- rectangular in plan, rests on a 2-foot high concrete foundation, and has a side-gable roof
- walls sheathed with clapboard over original vertical board-and-batten
- wide eave overhangs with decorative-cut rafter and purlin tails
- square bay projects from the north end of the west wall; two 8-light casement windows on the front and 4-light fixed windows on the sides
- corbeled brick chimney near the roof ridge

## Footprint mismatch

Minor: Microsoft ML footprint 20.7x7.65m used as-is; square west bay and west platform project beyond footprint as in photos/text.

## Gaps

- Heights by photo proportion (eave 3.9m, ridge 6.4m); ML height 3.16m rejected, manifest total 7.02m close to ridge+chimney
- Wall color dark brown inferred from B/W photos (dark-painted clapboard); exact hue unknown
- Bay casement muntin grid simplified; chain rail approximated by two straight rails
- Adjacent small white shed in photo p.1 is not the subject and was not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
