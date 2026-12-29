---
nrhp_ref: '02000214'
nrhp_refs_all:
- '02000214'
name: Billings West Side School
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 415 Broadwater Ave.
gers_id: 16046b49-f21a-47cc-9157-48ece9594f45
status: finished
publishable: true
held_reason: null
lon: -108.5261791
lat: 45.7777856
eave_height_m: 6.23
total_height_m: 11.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000214.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000214.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000214
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/02000214.py
model_file: models/montana/yellowstone/models-by-gers/16046b49-f21a-47cc-9157-48ece9594f45.gltf
index: models/montana/yellowstone/index.yaml
---

# 02000214 — Billings West Side School

415 Broadwater Ave., Billings, Yellowstone County, Montana.

Status **finished**. GERS `16046b49-f21a-47cc-9157-48ece9594f45`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000214.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, rectangular building with a daylight basement
- arched and pedimented openings, rusticated masonry at the basement level
- flat roof with a detailed cornice
- facade (south elevation) is the original, rectangular, 1909 portion
- Three, one-over-one windows are centered at each story within the two outer bays
- large arched window opening at the second story level

## Gaps

- FOOTPRINT MISMATCH: Overture footprint merges historic east block (x5.6..23.6,y-25.5..29.7) with non-contributing c.1960 L-shaped admin/gymnasium southwest and small east shed; model sculpts historic block only, admin/gym+shed omitted. North-centre footprint strip y29.7..32.4 not in photos, omitted.
- Raised-letter inscriptions (A.D. 1909/BROADWATER/GRADE SCHOOL) represented as limestone panels, no letter geometry.
- Section boundaries 1909/1917/1922 along east/west elevations inferred from text sequence; heights photo-proportioned.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
