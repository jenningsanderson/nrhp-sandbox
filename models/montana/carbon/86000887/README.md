---
nrhp_ref: '86000887'
nrhp_refs_all:
- '86000887'
name: Joliet High School
state: montana
county: Carbon
county_slug: carbon
city: Joliet
address: Main St.
gers_id: 6f82927e-a4f3-4a6e-9861-8edb7bbd7157
status: finished
publishable: true
held_reason: null
lon: -108.97453193333334
lat: 45.48720037948718
eave_height_m: 6.12
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000887.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000887.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000887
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
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000887.py
model_file: models/montana/carbon/models-by-gers/6f82927e-a4f3-4a6e-9861-8edb7bbd7157.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.97453193333334
  lat: 45.48720037948718
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000270000005ff646086a3e5bc0977730bd58be464034d021156b3e5bc0e90df7915bbe4640fc034070703e5bc0e5000baa57be464074f5be4c6f3e5bc022c9079854be4640de9f41f9713e5bc03582e8a452be4640979af342703e5bc0318fa1084ebe4640aa8482ad6d3e5bc0139ed0eb4fbe4640103922846c3e5bc0d9edb3ca4cbe464036c82423673e5bc05a78a8b750be46400cb90842683e5bc0647616bd53be4640977a713d653e5bc0165dcdf055be4640322bca5b643e5bc094cca09053be4640aeb6627f593e5bc06058fe7c5bbe46400e356502593e5bc03d409c2c5abe46409fe74f1b553e5bc0779494055dbe46401d120885523e5bc0dace520d56be4640cc39c2b34e3e5bc008eb5ad658be46400635327e503e5bc041c351a85dbe464072c0ae264f3e5bc0178623a35ebe464042678819503e5bc0fe7f9c3061be4640bef561bd513e5bc0c9586dfe5fbe464017dc6a31533e5bc0f7e406e863be4640ace3f8a1523e5bc0a370e25064be46407c2eae4c533e5bc03d8b941c66be4640778eb74b513e5bc08a50b69267be464052c36d23543e5bc0d3fdf73b6fbe4640ab1f402b553e5bc0b09dde7b6ebe46403300af2a563e5bc00206932c71be46402a255f645d3e5bc08de7d8e66bbe464049d74cbe593e5bc063cf431262be46400d2f2d8f5a3e5bc0275b6e7a61be46401fc830dd5a3e5bc0ebb24e4b62be4640dbe09fad5e3e5bc052561d835fbe46407649415c5e3e5bc0ff4355a75ebe46403139ffc0663e5bc06292808758be4640fb534f8b663e5bc062da37f757be4640a2f14410673e5bc0f10ae99557be464083d5fd08683e5bc04f7d7b325abe46405ff646086a3e5bc0977730bd58be4640
  bbox:
  - -108.9757064
  - 45.4867185
  - -108.9735536
  - 45.4878288
  index_anchor_offset_m: 38.16
---

# 86000887 — Joliet High School

Main St., Joliet, Carbon County, Montana.

Status **finished**. GERS `6f82927e-a4f3-4a6e-9861-8edb7bbd7157`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000887.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rests on a 12' rubble stone concrete foundation or basement
- common bond brick building has a continuous sandstone belt course
- facade or south wall is symmetrical with a projecting gable at the center
- gable projection has seven tall narrow windows at both elevations
- flanked by seven windows on either side at the upper elevation
- belt course crosses the cornice, accentuated by a corbelled stone detailing

## Gaps

- FOOTPRINT MISMATCH MAJOR: Overture/OSM campus polygon 168x123m incl. later elementary/additions excluded from nomination; historic 1912+1938 core only, centred, axis 27deg. Coordinator rematch/placement required.
- Cornice 7.7/gable 10.0 photo-ratio (ML 6.12 low); belfry omitted per removal (1912/1938 photos show it); some infill panels modeled, others as windows; gym east 8 paired at join partly hidden.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
