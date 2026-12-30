---
nrhp_ref: '92000086'
nrhp_refs_all:
- '92000086'
name: Ricen, Dr. Leo, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2624 NW. Overton St.
gers_id: 97117bc5-e980-4182-9a9b-c215bd4ee2fe
status: finished
publishable: true
held_reason: null
lon: -122.70532190769231
lat: 45.531625815384615
eave_height_m: 3.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000086
  review: pipeline/manual-review/92000086-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/92000086.py
model_file: models/oregon/multnomah/models-by-gers/97117bc5-e980-4182-9a9b-c215bd4ee2fe.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70532190769231
  lat: 45.531625815384615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000005971056f23ad5ec0db824a010ec4464083f0b27023ad5ec010f230a30ec446405fb8736124ad5ec09374289e0ec446403539c65f24ad5ec0c9456bfb0dc44640344d333825ad5ec0e18739f70dc4464064d1cf2f25ad5ec03031f1a20ac44640c3c2ff0c25ad5ec0c5f0c7a30ac44640cfe3e60a25ad5ec03d2762b609c44640ee47e58123ad5ec078e3eebd09c446408307bc8223ad5ec048bb760e0ac4464030f5f3a622ad5ec03079a8120ac446402af004b122ad5ec02e81a5040ec446405971056f23ad5ec0db824a010ec44640
  bbox:
  - -122.7053967
  - 45.5315464
  - -122.70524
  - 45.5316967
  index_anchor_offset_m: 0.27
---

# 92000086 — Ricen, Dr. Leo, House

2624 NW. Overton St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `97117bc5-e980-4182-9a9b-c215bd4ee2fe`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000086.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
