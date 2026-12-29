---
nrhp_ref: '97000254'
nrhp_refs_all:
- '97000254'
name: Geraldine Milwaukee Depot
state: montana
county: Chouteau
county_slug: chouteau
city: Geraldine
address: Railroad Ave., approximately 10 mi S of MT 80
gers_id: 5b3eda89-ebb6-4920-bc37-9deab419f251
status: finished
publishable: true
held_reason: null
lon: -110.2656156
lat: 47.6038737
eave_height_m: 5.0
total_height_m: 5.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000254.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000254.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000254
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
source_script: pipeline/manual/97000254.py
model_file: models/montana/chouteau/models-by-gers/5b3eda89-ebb6-4920-bc37-9deab419f251.gltf
index: models/montana/chouteau/index.yaml
---

# 97000254 — Geraldine Milwaukee Depot

Railroad Ave., approximately 10 mi S of MT 80, Geraldine, Chouteau County, Montana.

Status **finished**. GERS `5b3eda89-ebb6-4920-bc37-9deab419f251`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000254.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint fits text dims (29.3m long, 9.6m across bays vs 24ft main + projections); no mismatch beyond eaves/bays.
- Eave 3.55m/ridge 5.65m by photo end-width ratio; Overture height null, manifest area-default total 9.8m rejected. Chimneys to ~6.9m.
- GERALDINE lettering not modeled (blank sign panels both ends); west-end sign per text though p.3 shows none.
- Bank counts beyond text sentence follow photos pp.5/7 (extra centre banks); exact door/bank positions along 96ft are photo-proportioned inference.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
