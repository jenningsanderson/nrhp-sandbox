---
nrhp_ref: '88003437'
nrhp_refs_all:
- '88003437'
name: Lost Horse Fireman's Cabin (24RA197)
state: montana
county: Ravalli
county_slug: ravalli
city: Darby
address: Off Lost Horse Rd. near Bear Creek Pass
gers_id: 34e26e10-4004-4da1-a347-4ee69105cb59
status: finished
publishable: true
held_reason: null
lon: -114.49342063333334
lat: 46.13074348888889
eave_height_m: 2.45
total_height_m: 4.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88003437.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88003437.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88003437
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88003437.py
model_file: models/montana/ravalli/models-by-gers/34e26e10-4004-4da1-a347-4ee69105cb59.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.49342063333334
  lat: 46.13074348888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000090000007eda4d95949f5cc01ccf6740bd104740a2ad94af959f5cc0e7035d56bc1047400dac3eb2949f5cc0ee28290bba104740a9e96976939f5cc0bee60b10bb1047407f98ce98939f5cc0f9febc5fbb1047405045e0fe929f5cc058bf3edfbb1047400865d0bf939f5cc03aa05b9ebd104740ae47e17a949f5cc0ab2d2b03bd1047407eda4d95949f5cc01ccf6740bd104740
  bbox:
  - -114.4935111
  - 46.1306776
  - -114.4933469
  - 46.1307867
  index_anchor_offset_m: 2.05
---

# 88003437 — Lost Horse Fireman's Cabin (24RA197)

Off Lost Horse Rd. near Bear Creek Pass, Darby, Ravalli County, Montana.

Status **finished**. GERS `34e26e10-4004-4da1-a347-4ee69105cb59`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88003437.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- single log cabin 18' x 24' with a drive through type porch on the east wall
- 8 to 10" diameter lodge pole pine logs, saddle notched with random length log crowns with pointed ends; cabin is 11 logs high, continuous concrete foundation
- porch 12 feet wide and 20 feet long, 10" diameter posts on mortared native stone, railing 4' high with 4" poles
- 32" Z-frame door centered east, fixed 8 pane 44x28" window each side; sliding sash 46x28" centered north and south
- sawn cedar shingles; brick chimney 18"x28" slightly south and west of center

## Gaps

- Footprint oversized ~1.2x vs text 18x24ft cabin + 12x20ft porch (provisional match, Lost Horse Work Center); footprint kept as root.
- West-wall text placement contradictory; photo p.1 followed. Sign plaque blank.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
