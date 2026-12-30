---
nrhp_ref: '80002400'
nrhp_refs_all:
- '80002400'
name: Belt Jail
state: montana
county: Cascade
county_slug: cascade
city: Belt
address: Castner St.
gers_id: f7588331-79f6-44a5-9206-ce11a93c94d4
status: finished
publishable: true
held_reason: null
lon: -110.92860799999998
lat: 47.3859906
eave_height_m: 3.65
total_height_m: 4.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002400.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002400.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002400
  review: pipeline/manual-review/80002400-REVIEW.md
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
source_script: pipeline/manual/80002400.py
model_file: models/montana/cascade/models-by-gers/f7588331-79f6-44a5-9206-ce11a93c94d4.gltf
index: models/montana/cascade/index.yaml
anchor:
  lon: -110.92860799999998
  lat: 47.3859906
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-tierc-batchc/phase1.json
  footprint_wkb_hex: 01030000000100000005000000f1d4230d6ebb5bc0e20511a969b147405c3d27bd6fbb5bc0f4a44c6a68b147403881e9b46ebb5bc079ebfcdb65b14740ce18e6046dbb5bc0664cc11a67b14740f1d4230d6ebb5bc0e20511a969b14740
  bbox:
  - -110.928695
  - 47.385921
  - -110.928529
  - 47.386037
  index_anchor_offset_m: 46.71
---

# 80002400 — Belt Jail

Castner St., Belt, Cascade County, Montana.

Status **finished**. GERS `f7588331-79f6-44a5-9206-ce11a93c94d4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002400.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Assumptive size-based reassignment; verify stone jail identity in field/OSM
- Shed roof pitch approximated flat+parapet
- Barred windows suggested dark, no bar geometry

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/80002400-REVIEW.md`._
