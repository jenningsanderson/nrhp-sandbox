---
nrhp_ref: '75001083'
nrhp_refs_all:
- '75001083'
name: Conrad, Charles E., Mansion
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 313 6th Ave., E.
gers_id: 0ba8c52a-5b02-49bf-a805-0a1777b49666
status: finished
publishable: true
held_reason: null
lon: -114.30318584285715
lat: 48.19690961428571
eave_height_m: 6.9
total_height_m: 14.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001083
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
  footprint_mismatch: Footprint is a rotated 16.3x29.5m rectangle used as outer extent with the north
    porch inside the north edge; the small south notch in the polygon was not separately modeled. Eave
    7.2m follows Overture ML height 6.90m as eave; ridge/chimney heights by photo proportion.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/75001083.py
model_file: models/montana/flathead/models-by-gers/0ba8c52a-5b02-49bf-a805-0a1777b49666.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.30318584285715
  lat: 48.19690961428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000070000009dad725765935cc0a536cc2b3219484025462ae766935cc05938a4ac3a194840a646e8676a935cc006cab78839194840069a740069935cc0e69b23e131194840b9bd497867935cc0da1b7c61321948409c31715067935cc0b1886187311948409dad725765935cc0a536cc2b32194840
  bbox:
  - -114.3033695
  - 48.196824
  - -114.3030604
  - 48.1971031
  index_anchor_offset_m: 5.91
---

# 75001083 — Conrad, Charles E., Mansion

313 6th Ave., E., Kalispell, Flathead County, Montana.

Status **finished**. GERS `0ba8c52a-5b02-49bf-a805-0a1777b49666`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/75001083.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The early Norman style mansion and summer house were built in 1895
- The wood shingled frame structure has three stories and a basement
- Four dormer windows (2 on the east and 2 on the north) are set into the steep gable roof that forms the third floor
- Two bay windows are located on the east side of the building and one on the west
- Four large native stone chimneys on the southeast, southwest, east and north sides
- A balcony juts out from each of the 2 dormer windows on the second floor over the large formal front porch along the entire north side

## Footprint mismatch

Footprint is a rotated 16.3x29.5m rectangle used as outer extent with the north porch inside the north edge; the small south notch in the polygon was not separately modeled. Eave 7.2m follows Overture ML height 6.90m as eave; ridge/chimney heights by photo proportion.

## Gaps

- Photos are distant/tree-obscured; exact window counts per elevation inferred
- North dormers modeled as gable dormer windows with balconies over the porch (text wording is ambiguous)
- West roof slope left plain per text (dormers only east+north); west third-floor lighting unresolved
- Diamond leaded lights approximated with cross mullions; stone gate piers/fences and white trailer in photo not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
