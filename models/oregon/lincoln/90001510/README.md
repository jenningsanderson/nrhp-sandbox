---
nrhp_ref: '90001510'
nrhp_refs_all:
- '90001510'
name: St. John's Episcopal Church
state: oregon
county: Lincoln
county_slug: lincoln
city: Toledo
address: 110 NE Alder St.
gers_id: 81c97ad8-2258-4858-827e-f8bd4785bf14
status: finished
publishable: true
held_reason: null
lon: -123.93564777333333
lat: 44.62066986666667
eave_height_m: 5.3
total_height_m: 13.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001510.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001510.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001510
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: '{''note'': ''main church = south strip 18.3x7.9m + east portico bump; north lobe
    12.7x6.2m modelled as 1948 addition, possible rectory merge simplified''}'
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90001510.py
model_file: models/oregon/lincoln/models-by-gers/81c97ad8-2258-4858-827e-f8bd4785bf14.gltf
index: models/oregon/lincoln/index.yaml
anchor:
  lon: -123.93564777333333
  lat: 44.62066986666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000104a4edce0fb5ec0009efefd734f464062e3b0eae2fb5ec012dbdd03744f4640567a127de3fb5ec0d1196206744f4640b599547ee3fb5ec05a8ddb1e734f4640df180280e3fb5ec0e3005537724f46403ed983ffe3fb5ec00d800239724f46405c374a03e4fb5ec09d2cb5de6f4f4640dbda673ae0fb5ec079b2f6d26f4f4640107bfc39e0fb5ec061cc4c1f704f4640f9dc09f6dffb5ec0cd0c761e704f4640703e1af3dffb5ec02b6b9be2714f464087dc0c37e0fb5ec0c02a72e3714f4640bd7ca136e0fb5ec0e905442d724f464099e83ddfe0fb5ec01385f12e724f4640104a4edce0fb5ec0009efefd734f4640
  bbox:
  - -123.9357918
  - 44.6206001
  - -123.9355438
  - 44.6207283
  index_anchor_offset_m: 2.21
---

# 90001510 — St. John's Episcopal Church

110 NE Alder St., Toledo, Lincoln County, Oregon.

Status **finished**. GERS `81c97ad8-2258-4858-827e-f8bd4785bf14`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001510.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

{'note': 'main church = south strip 18.3x7.9m + east portico bump; north lobe 12.7x6.2m modelled as 1948 addition, possible rectory merge simplified'}

## Gaps

- North footprint lobe modelled as the described 1948 one-story addition; if it also merges the rectory/link, that portion is simplified to the addition form - main church strip + east portico bump in footprint are unambiguous
- Steeple height from photo proportions; Overture heightM 4.81 is below eave and not used
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001510 St. John's Episcopal Church — REVIEW**

Status: **publishable**

Evidence: Nomination Text Sec.7 read and Photos viewed from cache (east/
front, south, west+south, west+north, west): 1937 Ellis Lawrence Historic
Period Gothic church, two stories plus bell tower, unpainted wood shingle
siding, clipped-gable shingle roof, six Gothic-arched leaded windows on the
south second story (north similar), square multi-pane first-story windows,
east arched board-and-batten portico with red Gothic door, west
board-and-batten upper gable with bright red cross and recessed door,
shingled steeple at the west roof line, 1948 one-story north addition.

Iteration (render1 -> render2, vs photos): Render1 steeple louvers were red
(accent colour) and the east portico was too small/low versus the tall white
portico gable in the front photo. Darkened louvers, raised/widened portico
and its red arched door, made both gable triangles board-and-batten.
Render2 matches the south+east elevations and spire in the photos.

Gaps/held: Main church is the footprint's south strip (18.3x7.9 m) plus east
portico bump; the north lobe is modelled as the described 1948 addition —
if it also merges the rectory/link, that portion is simplified. Steeple
height from photo proportions. Not held.

Script: `pipeline/manual/90001510.py` · Renders: render1, render2

### Independent review (render3) — publishable
Reviewer did not sculpt. Cache nomination Text read + Photos pages rendered/viewed + render2 viewed. Largest: render2 east gable a giant cream batten triangle vs Text Sec.7 shingled surface behind portico and photo #1 (batten is west upper gable only, photo #5); portico too wide/low, addition west face missing a window. Fixed gable material, portico form/arch surround, addition window; render3 viewed vs south/east photos. Remaining: north-lobe rectory-merge caveat, slope not modelled. Not demoted.
Metadata iterations=3, renders render1-3.
