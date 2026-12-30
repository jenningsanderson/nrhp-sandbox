---
nrhp_ref: '83001064'
nrhp_refs_all:
- '83001064'
name: Gallatin County Jail
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 317 W. Main St.
gers_id: 0450c0e1-d7c0-448c-9ee0-7b9dd719fada
status: finished
publishable: true
held_reason: null
lon: -111.04224265714286
lat: 45.679632985714285
eave_height_m: 5.74
total_height_m: 8.88
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001064.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001064.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001064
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
  footprint_mismatch: 'Minor: Overture L footprint (15.3m wide x 35.6m deep, notch west) fits nomination
    dims (15.24m front width, 11.0+23.2m depth, east wall continuous) well; front/rear junction taken
    at footprint notch (front depth 12.7m vs text 11.0m). Porch projects south beyond footprint as in
    photo. 1961 NW addition placed in notch, inferred.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/83001064.py
model_file: models/montana/gallatin/models-by-gers/0450c0e1-d7c0-448c-9ee0-7b9dd719fada.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.04224265714286
  lat: 45.679632985714285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 0103000000010000000700000086b58c2fb5c25bc00facf424fad6464099e7d209b2c25bc0d3ef671dfad64640818efbfbb1c25bc0aaeffca204d746405c678d8bb4c25bc051ecb2a904d74640c1a2c794b4c25bc084d0e6ddfdd6464003339534b5c25bc0fb4800edfdd6464086b58c2fb5c25bc00facf424fad64640
  bbox:
  - -111.0423099
  - 45.6795079
  - -111.0421133
  - 45.6798298
  index_anchor_offset_m: 11.06
---

# 83001064 — Gallatin County Jail

317 W. Main St., Bozeman, Gallatin County, Montana.

Status **finished**. GERS `0450c0e1-d7c0-448c-9ee0-7b9dd719fada`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83001064.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- red brick "L"-shaped building
- front section measures 50'-0" wide and 36'-2" in depth and is two stories in height
- rear section extends to the north measures 37-2" width by 76' 1" in depth
- lofty one story structure with a low-pitched gable roof
- east wall of both portions is continuous
- south facade facing onto West Main Street is distinguished by a brick battlemented parapet capped with cast stone blocks

## Footprint mismatch

Minor: Overture L footprint (15.3m wide x 35.6m deep, notch west) fits nomination dims (15.24m front width, 11.0+23.2m depth, east wall continuous) well; front/rear junction taken at footprint notch (front depth 12.7m vs text 11.0m). Porch projects south beyond footprint as in photo. 1961 NW addition placed in notch, inferred.

## Gaps

- Height estimated from photo proportion; Overture ML height 5.74m rejected as too low for 2 stories + battlemented parapet (parapet 7.85m, merlons/corner caps 8.88m, rear eave 4.8m/ridge 6.45m).
- Only one exterior nomination photo (p.1 front); side/rear fenestration inferred from text (barred cell windows) - counts/positions not documented.
- 1961 one-story NW addition not visible in photo; modeled as plain low block in footprint notch, form inferred.
- Interior photos pp.3,5,7 (Pauly cells, cellblock, gallows) not modeled - exterior only.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
