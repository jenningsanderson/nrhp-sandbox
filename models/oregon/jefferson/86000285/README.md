---
nrhp_ref: '86000285'
nrhp_refs_all:
- '86000285'
name: Oregon Trunk Passenger and Freight Station
state: oregon
county: Jefferson
county_slug: jefferson
city: Metolius
address: Washington St. at the foot of Sixth St.
gers_id: a918b34b-761e-4a80-9cdd-1496a5815291
status: finished
publishable: true
held_reason: null
lon: -121.17876229999999
lat: 44.58744118
eave_height_m: 4.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000285.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000285.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000285
  review: pipeline/manual-review/86000285-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read
    from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86000285.py
model_file: models/oregon/jefferson/models-by-gers/a918b34b-761e-4a80-9cdd-1496a5815291.gltf
index: models/oregon/jefferson/index.yaml
anchor:
  lon: -121.17876229999999
  lat: 44.58744118
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000982dfe5b6e4b5ec02799e667344b46409d121093704b5ec0a36cdb41364b4640be94cb90744b5ec0a20106932c4b4640ef4f4e59724b5ec0916e3ab82a4b4640982dfe5b6e4b5ec02799e667344b4640
  bbox:
  - -121.1789896
  - 44.5872412
  - -121.1786108
  - 44.5875933
  index_anchor_offset_m: 4.0
---

# 86000285 — Oregon Trunk Passenger and Freight Station

Washington St. at the foot of Sixth St., Metolius, Jefferson County, Oregon.

Status **finished**. GERS `a918b34b-761e-4a80-9cdd-1496a5815291`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000285.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)
