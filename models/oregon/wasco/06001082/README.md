---
nrhp_ref: 06001082
nrhp_refs_all:
- 06001082
name: Maupin Section Foreman's House
state: oregon
county: Wasco
county_slug: wasco
city: Maupin
address: 601 Deschutes Access Rd.
gers_id: 05758053-7d31-40c6-bb65-292d6d90f18b
status: finished
publishable: true
held_reason: null
lon: -121.08436306000002
lat: 45.1684303
eave_height_m: 3.1
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001082
  review: pipeline/manual-review/06001082-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/06001082.py
model_file: models/oregon/wasco/models-by-gers/05758053-7d31-40c6-bb65-292d6d90f18b.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -121.08436306000002
  lat: 45.1684303
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000ea471ee365455ec0cddf2989919546402440f27368455ec04cc5c6bc8e9546409c621fae66455ec00ce2a8818b954640626a4b1d64455ec08efc0b4e8e954640ea471ee365455ec0cddf298991954640
  bbox:
  - -121.0845003
  - 45.1683199
  - -121.0842355
  - 45.1685039
  index_anchor_offset_m: 2.07
---

# 06001082 — Maupin Section Foreman's House

601 Deschutes Access Rd., Maupin, Wasco County, Oregon.

Status **finished**. GERS `05758053-7d31-40c6-bb65-292d6d90f18b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06001082.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
