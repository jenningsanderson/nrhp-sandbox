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
lon: -111.29554376000002
lat: 45.26929404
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
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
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
anchor:
  lon: -111.29554376000002
  lat: 45.26929404
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1d.json
  footprint_wkb_hex: 01030000000100000005000000f4a1b030e9d25bc093a751ed78a246409fdf9cb6ebd25bc09eb12fd978a24640f9e2e6afebd25bc01c075e2d77a246404da5fa29e9d25bc010fd7f4177a24640f4a1b030e9d25bc093a751ed78a24640
  bbox:
  - -111.2956368
  - 45.269262
  - -111.2954812
  - 45.2693154
  index_anchor_offset_m: 1.33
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
