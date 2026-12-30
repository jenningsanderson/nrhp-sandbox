---
nrhp_ref: '79001406'
nrhp_refs_all:
- '79001406'
name: U.S. Post Office
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 200 E. Broadway St.
gers_id: 91773c5a-4681-465d-a494-9a94f68efa43
status: finished
publishable: true
held_reason: null
lon: -113.99187155238096
lat: 46.872002
eave_height_m: 9.0
total_height_m: 16.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001406.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001406.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001406
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: C-shaped complex polygon (20 pts, ~85x98m bbox) used as-is including Broadway notch
    and service court; it is the whole Federal Building complex, not only the 1911-13 original (101x70ft).
    Annexes are part of the listed property per nomination.
  gaps_count: 7
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79001406.py
model_file: models/montana/missoula/models-by-gers/91773c5a-4681-465d-a494-9a94f68efa43.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99187155238096
  lat: 46.872002
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000002000000150000009309aea8777f5cc020b3b3e89d6f47406f021df7777f5cc04bf0e1ed9c6f474067d47c957c7f5cc09c58969e9f6f4740798489f57c7f5cc0a9f2e2699e6f474072906b9e7e7f5cc0ba71416c9f6f474066b49fd67e7f5cc0e40a94b99e6f4740fa111a1c807f5cc073abd6789f6f47408d2441b8827f5cc0f48eae2d976f47407fa081fd7c7f5cc0b47d7ece936f47409184d8f47b7f5cc0ee5bad13976f47408c43a275797f5cc0cb15399f956f474003fe3a817a7f5cc0c1bba651926f4740dbe621ae777f5cc03f11d5a5906f47404f19a485707f5cc03904334ba76f47402ca85e6d7b7f5cc0d10c3dbdad6f474084e453b67e7f5cc03bfc3559a36f4740d8a667307c7f5cc0b37a87dba16f474098eb23a67a7f5cc03a4ceabaa66f47408fb16e17757f5cc0ac6f6072a36f4740ed3da6ff767f5cc01b248e869d6f47409309aea8777f5cc020b3b3e89d6f474005000000ae69392b7d7f5cc0714e362f986f47403bea9e2b807f5cc0e7ee29ef996f474089fdaf847f7f5cc0e6a03a0c9c6f4740de1e84807c7f5cc0d53b81559a6f4740ae69392b7d7f5cc0714e362f986f4740
  bbox:
  - -113.9923535
  - 46.8716018
  - -113.9912428
  - 46.8724896
  index_anchor_offset_m: 28.28
---

# 79001406 — U.S. Post Office

200 E. Broadway St., Missoula, Missoula County, Montana.

Status **finished**. GERS `91773c5a-4681-465d-a494-9a94f68efa43`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001406.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- principal facade containing nine bays is symmetrically arranged from a center main entrance flanked by wide steps
- three-storey building originally had overall dimensions of 101' 2" X 70'
- Vertical dimensions include a 4' 6" boiler room, 10' 6" basement, 15' first storey, 13' second storey, 10' third storey, 4' 6" entablature and 2' 6" parapet
- engaged columns featuring Tuscan bases on plinths and displaying Corinthian capitals are interspersed between the windows spanning the second and third storeys
- Annex #1 has a three-bay principal facade replicating the movements and articulation of the original building
- spread-winged eagle relief

## Footprint mismatch

C-shaped complex polygon (20 pts, ~85x98m bbox) used as-is including Broadway notch and service court; it is the whole Federal Building complex, not only the 1911-13 original (101x70ft). Annexes are part of the listed property per nomination.

## Gaps

- Whole complex modeled (original + Annex #1 + Annex #2 + connectors) as one matched footprint; annex articulation simplified vs original
- Cream-brick east-centre/service-court elevations not differentiated from buff limestone (single wall material)
- Eagle relief and Greek fret band abstracted (disc / mullioned band); Corinthian capitals simplified to blocks
- Light court, greenhouse, loading platforms, interior court skylights not modeled
- Penthouse/fan-room exact positions estimated from photos/text; fan room dimensions from text
- Window sash patterns (casement vs 12/12, 9/9, 6/6) simplified to mullioned geometry
- Flagpole, lamps (blocks only), landscaping not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
