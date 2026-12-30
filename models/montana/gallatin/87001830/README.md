---
nrhp_ref: '87001830'
nrhp_refs_all:
- '87001830'
name: Gallatin Valley Seed Company
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 209 S. Wallace
gers_id: e735b194-fdfd-4f0f-ad86-3217576d4bd3
status: finished
publishable: true
held_reason: null
lon: -111.02901120909091
lat: 45.67709978181818
eave_height_m: 6.0
total_height_m: 15.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001830.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001830.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001830
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture polygon (~48x39m) merges the whole complex - seed plant plus contributing
    1-story brick warehouse to the north, c.1930 garage to the west, and non-contributing 1940s warehouse
    to the south (none modeled). Plant sculpted in SE portion only: east gable on polygon east edge, south
    wall on south edge, 34.0x17.4m; N/W/S polygon portions left empty, on-map placement approximate pending…'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001830.py
model_file: models/montana/gallatin/models-by-gers/e735b194-fdfd-4f0f-ad86-3217576d4bd3.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.02901120909091
  lat: 45.67709978181818
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 0103000000010000000b000000da160a7dd5c15bc0abaee87bb2d64640bfe7d19edcc15bc0d4ff8359b2d6464060b1868bdcc15bc0b5d1efb1aad6464005bf0d31dec15bc0791563aaaad646408841052cdec15bc02765f789a8d646405816f142dfc15bc015281884a8d646407058bf3edfc15bc0998235cea6d646402a70b20ddcc15bc0a5ba25dea6d64640e9ae3610dcc15bc0633b29dda7d64640d4e30863d5c15bc00f6be0fda7d64640da160a7dd5c15bc0abaee87bb2d64640
  bbox:
  - -111.0292518
  - 45.6769655
  - -111.0286491
  - 45.6773219
  index_anchor_offset_m: 15.65
---

# 87001830 — Gallatin Valley Seed Company

209 S. Wallace, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `e735b194-fdfd-4f0f-ad86-3217576d4bd3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001830.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- large, rectangular, three-story, wood frame building is covered with galvanized metal
- multiple machinery housings that project above the gently sloped gable roof
- continuous bank of four-over-four double hung windows extends along the length of the south elevation
- Large concrete loading docks are located on the west, east, and south elevations
- Evenly spaced four-over-one double hung windows light the fanning mill operations on the third floor

## Footprint mismatch

MAJOR: Overture polygon (~48x39m) merges the whole complex - seed plant plus contributing 1-story brick warehouse to the north, c.1930 garage to the west, and non-contributing 1940s warehouse to the south (none modeled). Plant sculpted in SE portion only: east gable on polygon east edge, south wall on south edge, 34.0x17.4m; N/W/S polygon portions left empty, on-map placement approximate pending corrected footprint.

## Gaps

- Heights by photo proportion (eave 10.2m, ridge 12.6m, headhouse 15.65m); Overture ML height 6.0m rejected as incompatible with 3 industrial stories - flagged
- North elevation fenestration inferred (photo shows east+south only); west gable inferred from text dock/doors
- Painted sign rendered as blank band, no lettering; small west office addition not modeled
- Other contributing complex buildings (N brick warehouse, W garage) not modeled - footprint merges them

## Judge / review summary

_No judge/review summary recorded in index.yaml._
