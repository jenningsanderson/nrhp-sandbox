---
nrhp_ref: '86000065'
nrhp_refs_all:
- '86000065'
name: First Presbyterian Church
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 215 Fifth Ave. S
gers_id: 8f8d3afd-1a28-44d2-9aba-97e36e60f71d
status: finished
publishable: true
held_reason: null
lon: -109.4265061
lat: 47.0634293
eave_height_m: 6.5
total_height_m: 13.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000065
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000065.py
model_file: models/montana/fergus/models-by-gers/8f8d3afd-1a28-44d2-9aba-97e36e60f71d.gltf
index: models/montana/fergus/index.yaml
---

# 86000065 — First Presbyterian Church

215 Fifth Ave. S, Lewistown, Fergus County, Montana.

Status **finished**. GERS `8f8d3afd-1a28-44d2-9aba-97e36e60f71d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000065.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1912 cut stone church and more recently completed brick wing addition
- high square sanctuary, intersecting wood shingle gable roofs; south corner three-story square crennelated bell tower, two dressed stone string courses
- gables shouldered (crow steps); engaged buttresses with dressed stone weathering caps; oculus windows near apex of gable end walls
- windows all gothic arches, splayed dressed jambs, stained leaded glass; dressed cornice with dentils on flat roof wing at north corner; exposed rafter ends
- vestibule of cut stone on southeast wall; basement windows wood
- brick wing one-story Norman brick, wood shake hat roof (low slope hip with monitor), undercut fascia with vertical battens, random small fixed lites southeast, vertical casement/fixed elsewhere

## Gaps

- Footprint is whole complex (54.8x51.3m, courtyard notch); stone/brick zone split inferred from outline steps + photos (stone SW square, brick north strip + east hat-roof leg), flagged not surveyed.
- No Overture height; heights photo-scaled. Match provisional (NRHP point >50m despite exact address/name).
- Brick wing walls and shake roofs share roof material (4-material palette); fascia trim separates. Plywood storage shed at back not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
