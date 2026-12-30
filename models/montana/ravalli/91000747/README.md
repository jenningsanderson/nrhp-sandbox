---
nrhp_ref: '91000747'
nrhp_refs_all:
- '91000747'
name: IOOF Hall
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 217--219 Main St.
gers_id: 800e1dea-854c-4bf8-9075-28e4b6bf9e77
status: finished
publishable: true
held_reason: null
lon: -114.09373068571428
lat: 46.51052777142858
eave_height_m: 5.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000747.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000747.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000747
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000747.py
model_file: models/montana/ravalli/models-by-gers/800e1dea-854c-4bf8-9075-28e4b6bf9e77.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09373068571428
  lat: 46.51052777142858
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000070000002ab3f798fe855cc03d6eae505a4147407c1574d602865cc06c62dc685b414740dbd5f55503865cc09835b1c05741474041310d1e01865cc06efeba2e5741474037ac04e6fc855cc069893a1856414740d8eb8266fc855cc0a8f68ebf594147402ab3f798fe855cc03d6eae505a414740
  bbox:
  - -114.0939536
  - 46.5104399
  - -114.0935303
  - 46.5106021
  index_anchor_offset_m: 1.15
---

# 91000747 — IOOF Hall

217--219 Main St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `800e1dea-854c-4bf8-9075-28e4b6bf9e77`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000747.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, brick, rectangular (42'xlOO 1 ), two-part commercial block, with a built-up roof
- raised center of the parapet contains the legend "I.O.O.F."
- tiny sixteen brick pilasters (two in the south section, 14 in the north)
- Five large, evenly-spaced, 1-over-l, doublehung windows are located across the second story of the north section
- extra-tall garage door has been installed on the facade
- paneled wood door at the extreme north side of the second floor opens onto a wooden fire escape

## Gaps

- Heights inferred (no Overture height).
- I.O.O.F. parapet lettering not modeled; segmental arches semicircular approximation.
- Manifest match provisional (footprint dims match text exactly).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
