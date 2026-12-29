---
nrhp_ref: '89000155'
nrhp_refs_all:
- '89000155'
name: Lockhart, Caroline, Ranch
state: montana
county: Carbon
county_slug: carbon
city: Dead Hill
address: Davis Creek, 70 mi. S of Hardin
gers_id: fb772406-3f83-4c9f-b860-cfb83b9840f8
status: finished
publishable: true
held_reason: null
lon: -108.24058549299997
lat: 45.13804765400005
eave_height_m: 2.7
total_height_m: 4.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000155.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000155.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000155
  review: pipeline/manual-review/89000155-REVIEW.md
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
source_script: pipeline/manual/89000155.py
model_file: models/montana/carbon/models-by-gers/fb772406-3f83-4c9f-b860-cfb83b9840f8.gltf
index: models/montana/carbon/index.yaml
---

# 89000155 — Lockhart, Caroline, Ranch

Davis Creek, 70 mi. S of Hardin, Dead Hill, Carbon County, Montana.

Status **finished**. GERS `fb772406-3f83-4c9f-b860-cfb83b9840f8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000155.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- 13 other contributing resources (cabins, bunk/store, shop, garage, corrals etc) not modeled; main house only
- ML footprint irregular/merged ells; roof prisms simplified vs actual intersecting ell roofs
- North fenestration inferred; interior 12-room plan not modeled
- Colours from B/W photos + log/shingle text

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/89000155-REVIEW.md`._
