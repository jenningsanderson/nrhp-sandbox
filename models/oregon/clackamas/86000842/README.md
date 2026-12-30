---
nrhp_ref: '86000842'
nrhp_refs_all:
- '86000842'
name: Zigzag Ranger Station
state: oregon
county: Clackamas
county_slug: clackamas
city: Zigzag
address: Mt. Hood National Forest
gers_id: 71ed7745-6838-4465-a108-1b6fa30658d1
status: held
publishable: false
held_reason: District of 21 buildings/19 contributing; single footprint (299m2) identity unestablished
  vs listed buildings (Timber Office 800sqft etc.) - rematch/identify building before publishing
lon: -121.9417952
lat: 45.3429304
eave_height_m: 5.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000842.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000842.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000842
quality:
  verdict: held
  held_reason: District of 21 buildings/19 contributing; single footprint (299m2) identity unestablished
    vs listed buildings (Timber Office 800sqft etc.) - rematch/identify building before publishing
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint 299m2 vs Timber Office ~74m2 floor area; complex/district, one polygon
    only
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86000842.py
model_file: models/oregon/clackamas/models-by-gers/71ed7745-6838-4465-a108-1b6fa30658d1.gltf
index: models/oregon/clackamas/index.yaml
---

# 86000842 — Zigzag Ranger Station

Mt. Hood National Forest, Zigzag, Clackamas County, Oregon.

Status **held** — held: District of 21 buildings/19 contributing; single footprint (299m2) identity unestablished vs listed buildings (Timber Office 800sqft etc.) - rematch/identify building before publishing. GERS `71ed7745-6838-4465-a108-1b6fa30658d1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000842.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint 299m2 vs Timber Office ~74m2 floor area; complex/district, one polygon only

## Gaps

- HELD (preserved): district/complex - single footprint identity not established, 299m2 irregular vs any listed building, queue point 38m away; do not publish as Zigzag Ranger Station whole. Independent review: 1.5-story scale, dormer band, west stone chimney
- Colours from B&W photos/text, heights estimated; form is Timber-Office-type only, identity unproven

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86000842 Zigzag Ranger Station — HELD**

### Evidence
Substitute Wikipedia/Oregon Encyclopedia (cache absent, NPS not fetched, NOT photo-reviewed): 19-contributing-building Cascadian-rustic CCC district; office-type 2-story batten/clapboard, gable shake roof, dormers, stone chimney, timber porches. Model is office-type volume in given footprint only.

### Iterations (render1 viewed, fixed, render2 viewed)
Render1 roof ridge wrong way swallowing windows/dormers -> set axis along long edge. Render2 dormers floated on irregular-footprint roof fan -> omitted, gap noted. Porch/chimney/two-tone siding read.

### Gaps
HELD: district/complex, single footprint identity unestablished, 299m2 irregular vs office 53x41ft=202m2, queue point 38m away. Rematch/identify building before publishing. Dormers omitted.

Script: pipeline/manual/86000842.py; renders render1 / render2. No manifest/progress edits.

### Independent review (render3)
HELD (preserved). Nomination Text+Photos read/viewed: 21-building district, 19 contributing; footprint 299m2 matches no listed building clearly (Timber Office #2003 800sqft 1.5-story, Main Office 3930sqft 1-story 1966, Carpenter Shop 4000sqft), queue point 38m away - identity unestablished, do not publish. Fixes within held model: 2-story->1.5-story scale, two dormers on edge0 slope, exterior stone chimney west facade + interior brick chimney. Render3 viewed. Rematch/identify building first.
