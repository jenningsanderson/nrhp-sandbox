---
nrhp_ref: '98001297'
nrhp_refs_all:
- '98001297'
name: Zion Swedish Evangelical Lutheran Church
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 524 Cedar St.
gers_id: 874b2e14-968a-4a99-ada8-2c1ea769399b
status: finished
publishable: true
held_reason: null
lon: -112.95041839999999
lat: 46.1248558
eave_height_m: 5.44
total_height_m: 13.43
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001297.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001297.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001297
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
  footprint_mismatch: 'Minor: rotated rectangle 22.1x10.1 m fits nave (3x5 bays); tower face protrudes
    ~0.6 m east of polygon as in photo, pent bays flush.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/98001297.py
model_file: models/montana/deer_lodge/models-by-gers/874b2e14-968a-4a99-ada8-2c1ea769399b.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.95041839999999
  lat: 46.1248558
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000005dde1caed53c5cc0f7216fb9fa0f47403ca41820d13c5cc0b6662b2ff90f47401ea5129ed03c5cc02672c119fc0f474040df162cd53c5cc0662d05a4fd0f47405dde1caed53c5cc0f7216fb9fa0f4740
  bbox:
  - -112.950542
  - 46.124792
  - -112.950233
  - 46.124928
  index_anchor_offset_m: 2.43
---

# 98001297 — Zion Swedish Evangelical Lutheran Church

524 Cedar St., Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `874b2e14-968a-4a99-ada8-2c1ea769399b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98001297.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, brick gable-front church with a common rectangular plan and a central tower and steeple
- three-bays wide and five-bays long
- east facade features a central, three-stage rectangular tower and steeple
- tented roof forms the steeple, ball-shaped finial
- lower two stages sheathed in wood shingle siding
- lantern features pairs of gothic-arched, louver openings on each face

## Footprint mismatch

Minor: rotated rectangle 22.1x10.1 m fits nave (3x5 bays); tower face protrudes ~0.6 m east of polygon as in photo, pent bays flush.

## Gaps

- North elevation not described in S7; 5 lancets + basement windows mirrored from south (inference)
- Tower protrudes 0.6 m east of footprint rectangle (pent bays recessed in photo)
- Ridge/lantern/spire heights by photo proportion within manifest total 13.43 m; eave is Overture 5.44 m

## Judge / review summary

_No judge/review summary recorded in index.yaml._
