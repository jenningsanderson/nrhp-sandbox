---
nrhp_ref: '79002053'
nrhp_refs_all:
- '79002053'
name: Reid School
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 460 NW Wall St.
gers_id: 8b6601e8-8816-4342-9577-66f5d05720ea
status: finished
publishable: true
held_reason: null
lon: -121.3170749
lat: 44.05536034285715
eave_height_m: 9.85
total_height_m: 11.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002053.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002053.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002053
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: '{''footprintExtentsM'': [17.7, 21.8], ''textDimsM'': [15.8, 18.3], ''note'': ''footprint
    inflated vs text; orientation/centre/projection agree''}'
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79002053.py
model_file: models/oregon/deschutes/models-by-gers/8b6601e8-8816-4342-9577-66f5d05720ea.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.3170749
  lat: 44.05536034285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000879c082c4a545ec06b042c03180746401523a69f4b545ec00bf6baa0190746406d0613da4d545ec09647927b15074640621976734c545ec0028ef3ed130746407ba933524a545ec03e3c4b9011074640ed25321848545ec01f2b9db415074640879c082c4a545ec06b042c0318074640
  bbox:
  - -121.3172517
  - 44.0552235
  - -121.3169003
  - 44.0554696
  index_anchor_offset_m: 1.53
---

# 79002053 — Reid School

460 NW Wall St., Bend, Deschutes County, Oregon.

Status **finished**. GERS `8b6601e8-8816-4342-9577-66f5d05720ea`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002053.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

{'footprintExtentsM': [17.7, 21.8], 'textDimsM': [15.8, 18.3], 'note': 'footprint inflated vs text; orientation/centre/projection agree'}

## Gaps

- Footprint extents 17.7x21.8m exceed text 15.8x18.3m by ~2-3m (terraces/steps?): walls to text dims centred/oriented on footprint, central projection matches bent NE footprint face
- Fire escapes in 1979 rear photo omitted (later addition, not in text description); window pivot divisions simplified to paired panels
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002053 Reid School — REVIEW**

Status: **publishable**

Evidence: Nomination Text Item 7 read and Photos viewed from cache (1979
front/rear, c.1914, 1992 entrance/north and east/north): 1914 three-story
rock-cut tuff school, 52x60 ft, oriented NE, grey-brown tuff with dark stone
trim/belt course/parapet coping, slightly projecting central facade section,
round-arched portal, false triangular pediment breaking the parapet, paired
windows in three wide bays each side of centre, two-tier centre ribbon
windows, escutcheons, rear similar without projection, ends blind except a
central bay per story.

Iteration (render1 -> render2, vs photos): Render1 viewed the rear/end and
windows were too wide/square with a tiny pediment. Re-rendered from the NE
front, narrowed/tallened windows to photo proportions, widened/raised the
pediment and portal arch, shrank escutcheons, segmented the flat roof and
converted belt/parapet boxes to open bands (box top caps showed through the
roof in the painter render). Render2 matches the formal pedimented stone
facade in the front photos.

Gaps/held: Footprint extents 17.7x21.8 m exceed text 15.8x18.3 m by ~2-3 m;
walls built to text dims centred/oriented on the footprint (central
projection matches the bent NE footprint face). Later fire escapes omitted.
Not held.

Script: `pipeline/manual/79002053.py` · Renders: render1, render2

### Independent review (render3) — publishable
Reviewer did not sculpt. Cache nomination Text read + Photos pages rendered/viewed + render2 viewed. Largest: render2 single wide panel per bay vs Text 'pivot windows grouped in pairs making up three wide bays each side of centre' and front photos; no wood spandrels. Rebuilt paired bays front/rear/ends + spandrels, respaced after first render3 merged pairs into banks; final render3 viewed vs 1979 front photo. Remaining: footprint inflation noted, ribbon-window grid/medallion simplified, fire escapes omitted. Not demoted: footprint orientation/centre/projection agree, walls at text dims.
Metadata iterations=3, renders render1-3.
