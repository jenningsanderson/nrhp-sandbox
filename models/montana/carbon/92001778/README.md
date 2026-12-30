---
nrhp_ref: '92001778'
nrhp_refs_all:
- '92001778'
name: IOOF Hall and Fromberg Co-operative Mercantile Building
state: montana
county: Carbon
county_slug: carbon
city: Fromberg
address: 123 W. River St.
gers_id: 00cb6ed1-e36c-4667-b881-fb92db0e125e
status: finished
publishable: true
held_reason: null
lon: -108.90841576666668
lat: 45.39204498888889
eave_height_m: 4.48
total_height_m: 9.98
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001778.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001778.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001778
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: ML footprint 66.1x39.4m merges whole downtown block, not this building.
    Evidence form 10.2m wide x 21.5m deep anchored at polygon SW corner (south front on W. River St, west
    wall on Montana Ave per text NW-corner lot); remainder of polygon left empty. ML height 4.48m rejected
    (two-story parapet ~8.6m by photo). Coordinator/GIS re-match needed; do not scale model to polygon.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92001778.py
model_file: models/montana/carbon/models-by-gers/00cb6ed1-e36c-4667-b881-fb92db0e125e.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.90841576666668
  lat: 45.39204498888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/carbon-churn/phase1.json
  footprint_wkb_hex: 0103000000010000001b0000008065a549293a5bc040715bb631b246401333b1af2b3a5bc01cf79caa31b24640de7b139e2b3a5bc09188df032ab2464001bcaa58213a5bc02071d9322ab24640136f53f2203a5bc0035e66d828b246409c0d43f5203a5bc05c2d663a2ab2464007db3e9a203a5bc0d307dc0429b2464072ed5575203a5bc0f17cab1a29b2464038dbdc981e3a5bc0c1f80e2329b24640f71cfdd41d3a5bc0d3bf249529b24640f1170edf1d3a5bc0a19fa9d72db246407369577c1e3a5bc04ea14ed42db246405c2789801e3a5bc0be3c539e2fb24640ba6ea532203a5bc08280c6962fb24640dee8633e203a5bc0aa49f08634b24640d70b4ff9213a5bc0d9cd8c7e34b24640a770a9ef213a5bc04177932930b246409bf39da9213a5bc04d6d043d2fb2464048f542a6213a5bc06ce80bc62db24640bd8ffef2243a5bc0f56ff2b62db2464064e8d841253a5bc06b2a8bc22eb24640ec246c89263a5bc059edabbc2eb24640f2406491263a5bc034f1b33632b24640c2b68f26283a5bc08df4fd2f32b24640b695a828283a5bc087318e3633b246409dc36b4d293a5bc00ab4853133b246408065a549293a5bc040715bb631b24640
  bbox:
  - -108.9089164
  - 45.3918715
  - -108.9080708
  - 45.392228
  index_anchor_offset_m: 23.41
---

# 92001778 — IOOF Hall and Fromberg Co-operative Mercantile Building

123 W. River St., Fromberg, Carbon County, Montana.

Status **finished**. GERS `00cb6ed1-e36c-4667-b881-fb92db0e125e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001778.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular-shaped, two-story building
- brick walls laid in English bond, and is topped by a flat roof
- brick parapets with concrete coping
- parapets feature corbeled cornice
- east side parapet has four elongated steps
- concrete medallion inset at center of front parapet

## Footprint mismatch

MAJOR: ML footprint 66.1x39.4m merges whole downtown block, not this building. Evidence form 10.2m wide x 21.5m deep anchored at polygon SW corner (south front on W. River St, west wall on Montana Ave per text NW-corner lot); remainder of polygon left empty. ML height 4.48m rejected (two-story parapet ~8.6m by photo). Coordinator/GIS re-match needed; do not scale model to polygon.

## Gaps

- East elevation fenestration inferred (text: 2 inaccessible upper doors north end; stepped parapet not photographed).
- Medallion lettering suggested with blocks, not literal IOOF/1906 text geometry.
- Depth 21.5m and parapet 8.6m by photo proportion; no dimensions in text.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
