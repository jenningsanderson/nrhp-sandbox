---
nrhp_ref: '86000361'
nrhp_refs_all:
- '86000361'
name: Quartz Lake Patrol Cabin
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Foot of Quartz Lake
gers_id: 679a993b-4bf2-4c19-95c1-34c4e0b9a52b
status: finished
publishable: true
held_reason: null
lon: -114.1358375
lat: 48.8221315
eave_height_m: 5.0
total_height_m: 4.52
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000361.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000361.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000361
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture footprint 12.5x8.4m is roughly twice the evidence cabin+porch (7.9x3.7m
    from 12x18ft + 8ft extension); ML footprint oversized. Sculpted at evidence size along footprint long
    axis. Overture area-default heights 5.0/8.36m rejected.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000361.py
model_file: models/montana/flathead/models-by-gers/679a993b-4bf2-4c19-95c1-34c4e0b9a52b.gltf
index: models/montana/flathead/index.yaml
---

# 86000361 — Quartz Lake Patrol Cabin

Foot of Quartz Lake, West Glacier, Flathead County, Montana.

Status **finished**. GERS `679a993b-4bf2-4c19-95c1-34c4e0b9a52b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000361.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story log structure set on stone corner piers, measuring approximately 12x18'
- saddle-notched logs are wood chinked and the cabin is approximately five logs high
- pitched gable roof with an 8' front extension supported by columns, a cross beam, and vertical logs
- west end of the gable roof features a metal chimney
- Windows are covered with plywood and bars, to keep out bears
- pitched gable roof is covered with metal on wood sheathing

## Footprint mismatch

MAJOR: Overture footprint 12.5x8.4m is roughly twice the evidence cabin+porch (7.9x3.7m from 12x18ft + 8ft extension); ML footprint oversized. Sculpted at evidence size along footprint long axis. Overture area-default heights 5.0/8.36m rejected.

## Gaps

- Porch orientation toward NE end of footprint axis inferred from text (facing northeast towards the lake)
- Window positions on unseen walls inferred; interiors (Photos pp.3,5,7) not modeled
- Heights from 5-log wall/photo pitch; no dimensioned height in text

## Judge / review summary

_No judge/review summary recorded in index.yaml._
