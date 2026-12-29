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
lon: -108.9740551
lat: 45.4872767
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
