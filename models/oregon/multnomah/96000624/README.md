---
nrhp_ref: '96000624'
nrhp_refs_all:
- '96000624'
name: Olson, August, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2509 NE 18th St.
gers_id: 584860e2-0a48-445b-9a8e-d5bab7bf6adb
status: finished
publishable: true
held_reason: null
lon: -122.64762051818182
lat: 45.54073423636363
eave_height_m: 6.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000624.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000624.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000624
  review: pipeline/manual-review/96000624-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/96000624.py
model_file: models/oregon/multnomah/models-by-gers/584860e2-0a48-445b-9a8e-d5bab7bf6adb.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64762051818182
  lat: 45.54073423636363
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b00000012c138b874a95ec0b46103d836c546408925e5ee73a95ec04921dad836c546402a06a3ed73a95ec04a41b79734c546407379bd4571a95ec09e3f129b34c546400839944671a95ec01a5bbee435c546407f106ed770a95ec0af1a95e535c54640de2fb0d870a95ec07286e28e37c5464096dc723f71a95ec0dec60b8e37c546402b9c494071a95ec030911cfa38c5464071e07ab974a95ec048d3eaf538c5464012c138b874a95ec0b46103d836c54640
  bbox:
  - -122.6477493
  - 45.5406675
  - -122.6475123
  - 45.5408013
  index_anchor_offset_m: 1.75
---

# 96000624 — Olson, August, House

2509 NE 18th St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `584860e2-0a48-445b-9a8e-d5bab7bf6adb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000624.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
