---
nrhp_ref: '93001447'
nrhp_refs_all:
- '93001447'
name: Yucca Theatre
state: montana
county: Treasure
county_slug: treasure
city: Hysham
address: 520 Division St.
gers_id: 0f74e25e-ce06-47cc-a149-9c89cb0ae45e
status: finished
publishable: true
held_reason: null
lon: -107.23264184545455
lat: 46.2933735
eave_height_m: 5.37
total_height_m: 10.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001447.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001447.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001447
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/93001447.py
model_file: models/montana/treasure/models-by-gers/0f74e25e-ce06-47cc-a149-9c89cb0ae45e.gltf
index: models/montana/treasure/index.yaml
anchor:
  lon: -107.23264184545455
  lat: 46.2933735
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b0000002125d126e2ce5ac006f75ed78a254740c80a7e1be2ce5ac0f610e8a79325474008c08932e5ce5ac031cd74af93254740f07dbb36e5ce5ac01b3bf251902547400e2439aae4ce5ac0f2bb4450902547407f805ab1e4ce5ac054f0cae48a25474002486de2e4ce5ac054f0cae48a2547402cc71ae4e4ce5ac0a279a5d1892547400f8ccdd8e1ce5ac066bd18ca89254740b06c8bd7e1ce5ac0723788d68a2547402125d126e2ce5ac006f75ed78a254740
  bbox:
  - -107.2327401
  - 46.2932675
  - -107.2325343
  - 46.2935695
  index_anchor_offset_m: 1.47
---

# 93001447 — Yucca Theatre

520 Division St., Hysham, Treasure County, Montana.

Status **finished**. GERS `0f74e25e-ce06-47cc-a149-9c89cb0ae45e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001447.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story building of brick construction with a stuccoed exterior
- large battered towers which frame the front entrance
- entrance is centered and recessed between the towers
- ticket window is located centrally in the space below the balcony. It is an octagonal bay
- towers terminate in four square units, each crowned with a gently peaked polygonal dome
- curvilinear pedimented cornice spans the space between the towers

## Gaps

- Footprint fits (front tower strip, hall, west 1950 widening); no footprint mismatch
- Tower/pediment heights by photo proportion vs 14.3m front; Overture ML 5.37m is hall-wall only
- North patio shed awnings (1974) omitted; guest house at rear of lot outside footprint not modeled
- Tower slit panels shaded dark for legibility (recessed stucco in photo)
- Vega ends on tower caps removed 1987 and not replaced in model (per text); side/balcony vegas modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
