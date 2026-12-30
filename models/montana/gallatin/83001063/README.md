---
nrhp_ref: '83001063'
nrhp_refs_all:
- '83001063'
name: Bozeman National Fish Hatchery
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 4050 Bridger Canyon Rd.
gers_id: 456c7b5a-4c07-460f-8112-227f54caeade
status: finished
publishable: true
held_reason: null
lon: -110.97879558
lat: 45.70571872000001
eave_height_m: 5.5
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001063
  review: pipeline/manual-review/83001063-REVIEW.md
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
source_script: pipeline/manual/83001063.py
model_file: models/montana/gallatin/models-by-gers/456c7b5a-4c07-460f-8112-227f54caeade.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -110.97879558
  lat: 45.70571872000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000005000000d076f123a3be5bc08dd5e6ff55da464069d086b2a6be5bc0fe48111956da464069e78fc4a6be5bc09ad18f8653da4640be501b30a3be5bc04caa115553da4640d076f123a3be5bc08dd5e6ff55da4640
  bbox:
  - -110.9789287
  - 45.7056681
  - -110.9787073
  - 45.7057525
  index_anchor_offset_m: 1.87
---

# 83001063 — Bozeman National Fish Hatchery

4050 Bridger Canyon Rd., Bozeman, Gallatin County, Montana.

Status **finished**. GERS `456c7b5a-4c07-460f-8112-227f54caeade`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83001063.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Assumptive reassignment 786m N of queue point; verify superintendent house identity in field/OSM
- Bath cottage contributing building not modeled (no defensible separate footprint)
- Veranda U-wrap simplified to E porch; colours from B/W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/83001063-REVIEW.md`._
