---
nrhp_ref: '82003167'
nrhp_refs_all:
- '82003167'
name: Crail Ranch Buildings
state: montana
county: Gallatin
county_slug: gallatin
city: Gallatin Gateway
address: Meadow Village
gers_id: b02963a9-c090-4baa-8559-db3501a42edb
status: finished
publishable: true
held_reason: null
lon: -111.29555899999997
lat: 45.2692887
eave_height_m: 2.95
total_height_m: 5.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003167.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003167.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003167
  review: pipeline/manual-review/82003167-REVIEW.md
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
source_script: pipeline/manual/82003167.py
model_file: models/montana/gallatin/models-by-gers/b02963a9-c090-4baa-8559-db3501a42edb.gltf
index: models/montana/gallatin/index.yaml
---

# 82003167 — Crail Ranch Buildings

Meadow Village, Gallatin Gateway, Gallatin County, Montana.

Status **finished**. GERS `b02963a9-c090-4baa-8559-db3501a42edb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003167.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Assumptive size/site reassignment in corrected envelope; verify main house vs other cabins
- Older 12x16 cabin contributing building not modeled (no defensible separate footprint)
- Lean-to merged into footprint, not read separately

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/82003167-REVIEW.md`._
