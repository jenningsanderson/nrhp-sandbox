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
lon: -108.908715
lat: 45.3920376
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
