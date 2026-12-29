---
nrhp_ref: '92001780'
nrhp_refs_all:
- '92001780'
name: Benson, Dr. Theodore J., House
state: montana
county: Carbon
county_slug: carbon
city: Fromberg
address: 10 N. Montana
gers_id: 8c87cf36-1754-475a-b867-fa03db2f33bc
status: finished
publishable: true
held_reason: null
lon: -108.90955337799994
lat: 45.39232795200007
eave_height_m: 3.05
total_height_m: 7.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001780.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001780.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001780
  review: pipeline/manual-review/92001780-REVIEW.md
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 4
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92001780.py
model_file: models/montana/carbon/models-by-gers/8c87cf36-1754-475a-b867-fa03db2f33bc.gltf
index: models/montana/carbon/index.yaml
---

# 92001780 — Benson, Dr. Theodore J., House

10 N. Montana, Fromberg, Carbon County, Montana.

Status **finished**. GERS `8c87cf36-1754-475a-b867-fa03db2f33bc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001780.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Barn/garage W end lot (c2e946f3) contributing, separate footprint not modeled
- Footprint merges porch+main+rear additions; zone splits inferred from text/photo
- Address point inside is 12 Montana Ave N vs listed 10 N Montana (assumptive flagged)
- Colours from B/W photos + text materials

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/92001780-REVIEW.md`._
