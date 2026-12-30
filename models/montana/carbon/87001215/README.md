---
nrhp_ref: '87001215'
nrhp_refs_all:
- '87001215'
name: Bridger Coal Company House
state: montana
county: Carbon
county_slug: carbon
city: Bridger
address: 307 W. Broadway
gers_id: 078da921-1761-43a1-8e0f-a0eff1f52202
status: finished
publishable: true
held_reason: null
lon: -108.91740999999999
lat: 45.29604028
eave_height_m: 3.83
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001215.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001215.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001215
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'Minor: footprint 10.88x7.82m interpreted as main box + full-length south porch
    inside the polygon; shed rear addition protrudes ~1.7m north beyond footprint (text-confirmed feature
    absent from ML polygon).'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001215.py
model_file: models/montana/carbon/models-by-gers/078da921-1761-43a1-8e0f-a0eff1f52202.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.91740999999999
  lat: 45.29604028
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000001fcda2c1b73a5bc00833b78ce5a54640370f71bdb73a5bc038d73043e3a546400eb0a07ab53a5bc00953944be3a54640f66dd27eb53a5bc0d8ae1a95e5a546401fcda2c1b73a5bc00833b78ce5a54640
  bbox:
  - -108.9174656
  - 45.295998
  - -108.9173266
  - 45.2960688
  index_anchor_offset_m: 1.33
---

# 87001215 — Bridger Coal Company House

307 W. Broadway, Bridger, Carbon County, Montana.

Status **finished**. GERS `078da921-1761-43a1-8e0f-a0eff1f52202`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001215.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one story, hipped roof, four-square residence with a central brick chimney
- front porch that spans the length of the south facade
- porch has a wooden floor and turned roof support posts
- symmetrically organized with a central door flanked by one-over-one double hung windows
- Two, one-over-one double hung windows are set in both the east and west elevations
- small, shed roofed addition was appended to the rear of the house

## Footprint mismatch

Minor: footprint 10.88x7.82m interpreted as main box + full-length south porch inside the polygon; shed rear addition protrudes ~1.7m north beyond footprint (text-confirmed feature absent from ML polygon).

## Gaps

- Single photo (looking N); rear addition size/position approximate
- Sandstone foundation rendered light trim (no stone material slot)
- Turned posts approximated with bulge cylinders

## Judge / review summary

_No judge/review summary recorded in index.yaml._
