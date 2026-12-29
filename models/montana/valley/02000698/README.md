---
nrhp_ref: 02000698
nrhp_refs_all:
- 02000698
name: First National Bank of Glasgow
state: montana
county: Valley
county_slug: valley
city: Glasgow
address: 110 Fifth St. S
gers_id: f2f549fd-87c1-4ba8-aed0-fd1c64e59ec1
status: finished
publishable: true
held_reason: null
lon: -106.6366004
lat: 48.1946894
eave_height_m: 7.17
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000698.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000698.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000698
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/02000698.py
model_file: models/montana/valley/models-by-gers/f2f549fd-87c1-4ba8-aed0-fd1c64e59ec1.gltf
index: models/montana/valley/index.yaml
---

# 02000698 — First National Bank of Glasgow

110 Fifth St. S, Glasgow, Valley County, Montana.

Status **finished**. GERS `f2f549fd-87c1-4ba8-aed0-fd1c64e59ec1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000698.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- an "L" shaped, two-story, flat-roofed masonry building with a full basement
- exterior walls are brick, with sandstone water table and terra cotta sills, lintels, and cornice
- windows are all large, wood-frame, and fixed with one large light below divided two-light transoms
- second story level are also wood-frame, set in pairs of one-overone light double-hungs. Terra-cotta trim surrounds the window space, as well as brick panels below
- elaborate, terra cotta cornice with decorative dentils and uncarved frieze that extends to the top of the windows
- large square ventilation chimney protrudes from the center of the roof at the west half of the north wing

## Gaps

- FOOTPRINT MISMATCH: original 1-story extension west/south (text, photos pp.13/15) is absent from OSM L footprint; sculpted in the L notch (u-19.5..-8.5, v2.4..8.6) per evidence, flagged.
- Text window counts (east 5+10, north 3+2+8) vs photo p.11 bay counts do not cleanly agree (openings vs pairs); modeled to photo p.11 rhythm with text counts noted, flagged.
- ML height 7.17 m rejected; parapet/chimney heights inferred. Dark brick + light terra cotta from B/W photos; exact brick hue unknown.
- Corinthian capitals, dentils, balcony railing simplified; AC units/signage omitted as non-historic clutter.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
