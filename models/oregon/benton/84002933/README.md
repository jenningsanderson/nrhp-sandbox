---
nrhp_ref: '84002933'
nrhp_refs_all:
- '84002933'
name: Julian Hotel
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 105 SW 2nd St.
gers_id: ae4a36f8-b2bf-4fbb-a1f9-57d7948bb922
status: finished
publishable: true
held_reason: null
lon: -123.25974115
lat: 44.5637901375
eave_height_m: 13.55
total_height_m: 15.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002933.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002933.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002933
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84002933.py
model_file: models/oregon/benton/models-by-gers/ae4a36f8-b2bf-4fbb-a1f9-57d7948bb922.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.25974115
  lat: 44.5637901375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000008000000a72b8eb9a1d05ec02c674a4629484640efc3e688a1d05ec050b3f62d29484640a2b37169a1d05ec0afbb2f1d29484640e35de454a1d05ec08093b76d29484640c26e33709bd05ec0cf9893612648464094abb3b599d05ec07235b22b2d484640ba1281ea9fd05ec0a0dbf06030484640a72b8eb9a1d05ec02c674a4629484640
  bbox:
  - -123.2598709
  - 44.5636713
  - -123.2593817
  - 44.5639764
  index_anchor_offset_m: 9.83
---

# 84002933 — Julian Hotel

105 SW 2nd St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `ae4a36f8-b2bf-4fbb-a1f9-57d7948bb922`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002933.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Canopy shown full-length (later form, independent review); painted S wall sign omitted; voussoir/keystone detail simplified to white trim
- Height from 4 stories in text/photos; Overture floors=4, no heightM

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84002933 Julian Hotel — manual review**

- Verdict: **publishable**; GERS `ae4a36f8-b2bf-4fbb-a1f9-57d7948bb922`; script `pipeline/manual/84002933.py`
- Model: `models/oregon/by-gers/ae4a36f8-b2bf-4fbb-a1f9-57d7948bb922/model.gltf` (423428 bytes, 2897 tris, eave 13.55m total 15.3m, held=False)
- Sources: Text S7 read; Photos PDF pp.1,3,5,7,9,11 rendered and VIEWED (1903 tower era, 1912/1983 N+W, W, N, E).
- Renders: render1, render2 (iterations=2)

### Evidence
4-story red brick 76.5x100ft Georgian remodel (tower removed, not modeled), W/N principal, white banding/quoins, 8 upper windows/story W+N, E9 arched, S7 upper2, W cornice only, chimneys/fire escapes

### Iteration (render vs photo)
Render1 az150 N+W photo view checked: rhythm/quoins/storefronts match; no massing change needed. Render2 viewed (same az).

### Gaps / held
Canopy shortened, S painted sign omitted, voussoirs simplified to trim; height from 4 stories

### Independent review (iteration 3, 2026-12-27) — reviewer did NOT sculpt
- Verdict: **publishable**; held=False (preserved, no demote/promote)
- Sources re-read/viewed: cache Text S7 read; Photos pp.3/5/7/9/11 viewed (p.1 1903 tower era excluded from fix basis). Render2, script, REVIEW, metadata checked.
- Largest discrepancy fixed: N ground floor was 6 full storefronts, W canopy shortened, white band below 2nd-floor windows missing; N ground now 4 large windows + door (Text S7/Photo p.9), W canopy full-length later form (Text/Photo p.7), 3-course white band below 2nd windows added, W cornice projection increased.
- Rerun `python3 pipeline/manual/84002933.py 3` -> render3 VIEWED; fix reads correctly in render3 (far-side openings showing through roof in oblique painter render are a preview artifact, not geometry).
- Model now 423145 bytes, 2895 tris, eave 13.55m total 15.3m. Metadata iterations=3, renders 1-3, independentReview recorded. No manifest/progress/NPS touched.
