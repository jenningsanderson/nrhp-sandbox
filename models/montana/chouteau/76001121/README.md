---
nrhp_ref: '76001121'
nrhp_refs_all:
- '76001121'
name: Grand Union Hotel
state: montana
county: Chouteau
county_slug: chouteau
city: Fort Benton
address: 14th and Front Sts.
gers_id: bedbec01-530a-4be8-9898-bee07934b3cd
status: finished
publishable: true
held_reason: null
lon: -110.668224
lat: 47.816206
eave_height_m: 12.4
total_height_m: 12.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001121.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001121.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001121
  review: pipeline/manual-review/76001121-REVIEW.md
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/76001121.py
model_file: models/montana/chouteau/models-by-gers/bedbec01-530a-4be8-9898-bee07934b3cd.gltf
index: models/montana/chouteau/index.yaml
---

# 76001121 — Grand Union Hotel

14th and Front Sts., Fort Benton, Chouteau County, Montana.

Status **finished**. GERS `bedbec01-530a-4be8-9898-bee07934b3cd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/76001121.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture height 17.68 rejected vs 3-story text/photo; eave 12.4 modeled
- Window counts per facade approximate (photo 1 elevation)
- Chimneys removed 1960s per text, not modeled; PDF photo3 is Chouteau Co Jail misfiled, ignored

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/76001121-REVIEW.md`._
