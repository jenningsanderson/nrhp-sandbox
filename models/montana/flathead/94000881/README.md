---
nrhp_ref: '94000881'
nrhp_refs_all:
- '94000881'
name: Equity Supply Company Elevator and Creamery
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 50 First Ave. W. N.
gers_id: 1b8a7223-b491-44f9-94e0-13a28656dbe1
status: finished
publishable: true
held_reason: null
lon: -114.31707835714285
lat: 48.20417368571429
eave_height_m: 5.75
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000881.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000881.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000881
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000881.py
model_file: models/montana/flathead/models-by-gers/1b8a7223-b491-44f9-94e0-13a28656dbe1.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31707835714285
  lat: 48.20417368571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000b5e622194d945cc0e4631cc81f1a4840ff62111e48945cc01943948a211a48404cfdbca948945cc04d648b49241a4840ce62731f4a945cc0712601c5231a4840fe14223b4a945cc0f3604150241a484032337dc04d945cc006007d11231a4840b5e622194d945cc0e4631cc81f1a4840
  bbox:
  - -114.3172456
  - 48.2040949
  - -114.3169017
  - 48.2042332
  index_anchor_offset_m: 0.4
---

# 94000881 — Equity Supply Company Elevator and Creamery

50 First Ave. W. N., Kalispell, Flathead County, Montana.

Status **finished**. GERS `1b8a7223-b491-44f9-94e0-13a28656dbe1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000881.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- dominant feature ... is the group of metal-sheathed grain elevators topped by triangular cupolas
- property consists of two warehouses, two grain elevators, modern grain tanks, a creamery, and a shop
- elevator is of cribbed construction
- When built, the high point of the elevator was 58', but by 1927 two sections had been extended to 70' high
- Chutes extend from the elevators to the train tracks
- grain elevator is flanked by one-story warehouses on either side, parallel to the railroad tracks

## Gaps

- FOOTPRINT MISMATCH (major): provisional/low single polygon cannot represent the 6 contributing buildings; elevators with triangular cupolas (21.3m), loading chutes, both warehouses, shop and modern tanks are outside this footprint and deliberately not fabricated onto it. Coordinator: needs multi-footprint treatment or re-match before this reads as the complex.
- Block identity as creamery is inferred (length vs 60x80ft text, arched roof p.1); width 10.5m vs text 60ft/18.3m does not match, additions may account for difference. If footprint is actually a warehouse, roof form is wrong -- flagged.
- Sign shown as blank panel (no lettering geometry, no photo texture); exact paint color unknown from B/W photos, light painted metal/concrete per tone.
- North addition strip follows footprint jog; its fenestration inferred from p.11/p.17 additions.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
