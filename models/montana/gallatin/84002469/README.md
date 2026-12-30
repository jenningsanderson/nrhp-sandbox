---
nrhp_ref: '84002469'
nrhp_refs_all:
- '84002469'
name: Hotel Baxter
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 105 W. Main St.
gers_id: 782a500f-1947-44c4-b19f-1758f81f2f1f
status: finished
publishable: true
held_reason: null
lon: -111.07773641818181
lat: 45.679506554545455
eave_height_m: 4.32
total_height_m: 24.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002469.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002469.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002469
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture GERS footprint is only ~13.4m wide (east portion, 13.4x25m polygon)
    vs nine-bay south frontage in photo/text lots; Overture ML height 4.32m impossible for seven stories.
    Model sculpted to evidence form anchored at footprint SE (Main/Willson) corner: 27m south front extending
    west beyond polygon, 16m-deep seven-story block + 9m two-story north annex, parapet 23.2m/total 24.4m.
    Foot…'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/84002469.py
model_file: models/montana/gallatin/models-by-gers/782a500f-1947-44c4-b19f-1758f81f2f1f.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.07773641818181
  lat: 45.679506554545455
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000b00000044a51133fbc45bc07c40457af6d64640fefe83fef8c45bc017050b71f6d64640aa0029fbf8c45bc06f021df7f7d64640c28aae66f8c45bc046836ff5f7d64640e6ed6360f8c45bc056e2f038fbd646405df0b3dbf8c45bc07f619e3afbd64640161340d6f8c45bc0729307d8fdd64640fd4003fbf9c45bc05a5139dcfdd64640bc7f87fdf9c45bc014ed2aa4fcd646408b6b7c26fbc45bc0916a33a9fcd6464044a51133fbc45bc07c40457af6d64640
  bbox:
  - -111.077832
  - 45.6793958
  - -111.0776597
  - 45.6796222
  index_anchor_offset_m: 1.76
---

# 84002469 — Hotel Baxter

105 W. Main St., Bozeman, Gallatin County, Montana.

Status **finished**. GERS `782a500f-1947-44c4-b19f-1758f81f2f1f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002469.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- seven story brick structure
- northwest corner of Main Street and N. Willson Avenue
- two units: the seven story section on the south
- two story section on the north
- exterior brick walls are light buff in color
- gray-green terra cotta trim outlines three arches on the front (south) facade

## Footprint mismatch

MAJOR: Overture GERS footprint is only ~13.4m wide (east portion, 13.4x25m polygon) vs nine-bay south frontage in photo/text lots; Overture ML height 4.32m impossible for seven stories. Model sculpted to evidence form anchored at footprint SE (Main/Willson) corner: 27m south front extending west beyond polygon, 16m-deep seven-story block + 9m two-story north annex, parapet 23.2m/total 24.4m. Footprint join/width needs coordinator/GIS review; do not shrink model to polygon.

## Gaps

- Exact frontage/depth estimated from nine bays + photo proportion (no dimensions in text)
- Rooftop sign scaffold in photo omitted (undated, not in text); low penthouse only
- West/north fenestration inferred; annex width/depth estimated
- Robin Bar lettering not modeled (sign band only); lobby/mezzanine interior not modeled
- Terra cotta gray-green represented by trim/accent materials only

## Judge / review summary

_No judge/review summary recorded in index.yaml._
