---
nrhp_ref: '81000347'
nrhp_refs_all:
- '81000347'
name: Lower Bridger School
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: E of Bozeman
gers_id: ea10ed56-b90a-4167-886f-460bf7b1b21c
status: finished
publishable: true
held_reason: null
lon: -110.93184334
lat: 45.711688300000006
eave_height_m: 3.5
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000347.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000347.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000347
  review: pipeline/manual-review/81000347-REVIEW.md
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
source_script: pipeline/manual/81000347.py
model_file: models/montana/gallatin/models-by-gers/ea10ed56-b90a-4167-886f-460bf7b1b21c.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -110.93184334
  lat: 45.711688300000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000005000000d0e68244a4bb5bc03a048e041adb464094b7c8e2a3bb5bc078b81d1a16db46400c95dae6a1bb5bc054c8957a16db464048c49448a2bb5bc0161406651adb4640d0e68244a4bb5bc03a048e041adb4640
  bbox:
  - -110.9319011
  - 45.711612
  - -110.9317567
  - 45.711743
  index_anchor_offset_m: 1.64
---

# 81000347 — Lower Bridger School

E of Bozeman, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `ea10ed56-b90a-4167-886f-460bf7b1b21c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000347.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Assumptive reassignment to 7001 Bridger Canyon; verify school vs house in field/OSM
- Footprint larger than photo school (ML merge/privies?)
- Privies S not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/81000347-REVIEW.md`._
