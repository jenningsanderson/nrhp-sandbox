---
nrhp_ref: '100002362'
nrhp_refs_all:
- '100002362'
name: Federal Building and US Post Office-Bozeman
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 10 E. Babcock St.
gers_id: 2f054f65-0b9e-4421-96e2-8e8c29f09598
status: finished
publishable: true
held_reason: null
lon: -111.0364061
lat: 45.6778903
eave_height_m: 18.6
total_height_m: 26.52
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002362.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002362.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002362
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100002362.py
model_file: models/montana/gallatin/models-by-gers/2f054f65-0b9e-4421-96e2-8e8c29f09598.gltf
index: models/montana/gallatin/index.yaml
---

# 100002362 — Federal Building and US Post Office-Bozeman

10 E. Babcock St., Bozeman, Gallatin County, Montana.

Status **finished**. GERS `2f054f65-0b9e-4421-96e2-8e8c29f09598`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100002362.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- NO PHOTO: penthouse/screen/solar-array positions and side bay count (5) inferred from text; lettering/seals simplified to bars/discs, no text texture.
- FOOTPRINT MISMATCH: sorting protrusion only x-5.26..25.5 (eastern/central) + SW notch in main mass vs text implying sorting complements both side elevations - built per footprint, flagged.
- Parapet 71ft=21.64m/penthouse 87ft=26.52m per text; Overture 18.6m rejected.
- South main modeled 9 bays over footprint width (text 10 over full width) with unfenestrated end bays; loading platform within footprint southern strip.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
