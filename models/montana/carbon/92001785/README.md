---
nrhp_ref: '92001785'
nrhp_refs_all:
- '92001785'
name: Gibson, John, House
state: montana
county: Carbon
county_slug: carbon
city: Fromberg
address: 219 W. River St.
gers_id: 030f5b0c-df11-4f2c-9668-6caf6e9e93f0
status: finished
publishable: true
held_reason: null
lon: -108.910225
lat: 45.3919699
eave_height_m: 3.88
total_height_m: 5.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001785.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001785.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001785
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92001785.py
model_file: models/montana/carbon/models-by-gers/030f5b0c-df11-4f2c-9668-6caf6e9e93f0.gltf
index: models/montana/carbon/index.yaml
---

# 92001785 — Gibson, John, House

219 W. River St., Fromberg, Carbon County, Montana.

Status **finished**. GERS `030f5b0c-df11-4f2c-9668-6caf6e9e93f0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001785.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint ML L-plan matches text (front wing narrower, west step); rear vestibule projects ~0.85m north of ML north edge - FLAGGED small mismatch, built per text/photo p.5.
- Eave 3.35m/front ridge 5.55m/rear ridge 5.0m by photo ratio; Overture ML 3.88m, generic total 7.75m rejected. Chimney 6.55m.
- Garage+shed behind house (pp.7/9, contributing) excluded - separate, not in footprint/GERS.
- Aggregate glass/cobble texture not modeled (plain stucco); knee braces simplified to gable vertical trim + rafter tails; east/north window positions partly inferred.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
