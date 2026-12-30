---
nrhp_ref: '02000047'
nrhp_refs_all:
- '02000047'
name: Halfway House
state: montana
county: Stillwater
county_slug: stillwater
city: Columbus
address: 3951 MT 78
gers_id: 4304bf9d-35b0-4236-a3da-75b8f5a80bdd
status: finished
publishable: true
held_reason: null
lon: -109.33340834
lat: 45.56840554
eave_height_m: 6.0
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000047.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000047.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000047
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/02000047.py
model_file: models/montana/stillwater/models-by-gers/4304bf9d-35b0-4236-a3da-75b8f5a80bdd.gltf
index: models/montana/stillwater/index.yaml
anchor:
  lon: -109.33340834
  lat: 45.56840554
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-tierc-batchc/phase1.json
  footprint_wkb_hex: 010300000001000000050000000ae35de454555bc0f65ca626c1c84640862c1c5256555bc007bc276ac4c8464085ad7e1159555bc06de92c0ec2c846403e0455a357555bc05d8aabcabec846400ae35de454555bc0f65ca626c1c84640
  bbox:
  - -109.3335613
  - 45.5683225
  - -109.3333064
  - 45.5684941
  index_anchor_offset_m: 44.66
---

# 02000047 — Halfway House

3951 MT 78, Columbus, Stillwater County, Montana.

Status **finished**. GERS `4304bf9d-35b0-4236-a3da-75b8f5a80bdd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000047.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint merges house+porch+additions; porch wrap simplified to E front
- Chicken coop/garage outbuildings not modeled
- Colours from B/W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02000047 Halfway House — REVIEW (Tier C batch C 2026-12-28)**

Match: matched GERS 4304bf9d-35b0-4236-a3da-75b8f5a80bdd assumptive=True tier C distanceM 35.21
Evidence: Nearest 4304bf9d (35.2m, 199.3m2) accepted assumptive: only house-scale footprint within 81m in rural Stillwater Valley, square-ish plan = Four-Square+porch+additions merged; 3951 Highway 78 address point 192m NW is address/point offset, no competing house; 7a4e6801 (81m, 308m2, contains 2 Barham Road) rejected: addressed Barham Rd property SE, oversize

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000047.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000047.pdf (cache conflation/montana-tierc-batchc/cache/02000047-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3.5} mean 3.6. Footprint-fit >=2.5 required to publish.

### Gaps
- Footprint merges house+porch+additions; porch wrap simplified to E front
- Chicken coop/garage outbuildings not modeled
- Colours from B/W photos

Result: finished models/montana/stillwater/models-by-gers/4304bf9d-35b0-4236-a3da-75b8f5a80bdd.gltf bytes=54328 sha256=7943453e198a617297ef6f9a99c997a9f7bc85c1cc085be9db35d8ab08ce56c8
