---
nrhp_ref: '87001279'
nrhp_refs_all:
- '87001279'
name: Sharp's, Jay, Store
state: montana
county: Big Horn
county_slug: big_horn
city: Lodge Grass
address: 18 Helen St.
gers_id: da120811-1781-4a6a-947d-72cfd07ff899
status: finished
publishable: true
held_reason: null
lon: -107.36516342857144
lat: 45.31476371428572
eave_height_m: 5.0
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001279.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001279.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001279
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
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001279.py
model_file: models/montana/big_horn/models-by-gers/da120811-1781-4a6a-947d-72cfd07ff899.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.36516342857144
  lat: 45.31476371428572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000700000071a94a5b5cd75ac0221cb3ec49a846404eb9c2bb5cd75ac062a3acdf4ca84640452c62d861d75ac0d34a21904ba84640691cea7761d75ac034bbeead48a846404c512e8d5fd75ac069fcc22b49a846404c512e8d5fd75ac0c904fc1a49a8464071a94a5b5cd75ac0221cb3ec49a84640
  bbox:
  - -107.365347
  - 45.314718
  - -107.365012
  - 45.314846
  index_anchor_offset_m: 2.28
---

# 87001279 — Sharp's, Jay, Store

18 Helen St., Lodge Grass, Big Horn County, Montana.

Status **finished**. GERS `da120811-1781-4a6a-947d-72cfd07ff899`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001279.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint ML ~24.8x10.1m rotated 9.8deg sculpted in local u (west-rear->east-front)/v frame; rear volume split/stepped per photos, exact rear/north-addition extents inferred.
- Heights by photo ratio only (no Overture height): false front 5.8m, main flat roof 4.35m, south addition ~3.5m, rear ~3.1m, chimney 6.2m.
- Round signs on false front and cafe sign omitted; one rooftop vent kept (modern, photo). South windows boarded per text though 1981 photo p.1 shows them open/white-trimmed.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
