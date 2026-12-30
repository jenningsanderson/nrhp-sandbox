---
nrhp_ref: '81000351'
nrhp_refs_all:
- '81000351'
name: Pine Butte School
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: W of Bozeman
gers_id: f06d2eb2-994d-4d7a-89f4-e798bc6a1bc6
status: finished
publishable: true
held_reason: null
lon: -111.24934089999999
lat: 45.67041282
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000351.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000351.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000351
  review: pipeline/manual-review/81000351-REVIEW.md
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: Independent review recorded in judge_summary but no verdict or rubric scores; sculpting
    package verdict UNJUDGED (no JUDGE.md). Status field is separate.
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: 'False'
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/81000351.py
model_file: models/montana/gallatin/models-by-gers/f06d2eb2-994d-4d7a-89f4-e798bc6a1bc6.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.24934089999999
  lat: 45.67041282
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000ffc5d8aef5cf5bc0427bf5f1d0d54640292e7d9ef5cf5bc0671591bcced54640d6bf907af4cf5bc0070d58cdced54640ad57ec8af4cf5bc04eb3e501d1d54640ffc5d8aef5cf5bc0427bf5f1d0d54640
  bbox:
  - -111.2493703
  - 45.6703716
  - -111.2492968
  - 45.6704409
  index_anchor_offset_m: 8.51
---

# 81000351 — Pine Butte School

W of Bozeman, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `f06d2eb2-994d-4d7a-89f4-e798bc6a1bc6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000351.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- complex: frame shed (west) and two privies (south) are contributing but not the matched footprint, not modeled
- vestibule cap is pyramid approx of small gable
- footprint 5.4x7.5m is small for schoolhouse; taken as Overture truth

## Judge / review summary

independentReview: recorded (separate agent)
