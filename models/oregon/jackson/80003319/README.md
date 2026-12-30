---
nrhp_ref: '80003319'
nrhp_refs_all:
- '80003319'
name: First National Bank, Vaupel Store and Oregon Hotel Buildings
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 15 S. Pioneer St. and 70 E. Main St.
gers_id: 599c8ac6-5463-4a51-a1c2-7a6460da2a9d
status: finished
publishable: true
held_reason: null
lon: -122.71423870000002
lat: 42.19657585
eave_height_m: 9.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003319.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003319.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003319
  review: pipeline/manual-review/80003319-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **held** — HELD preserved, do not publish as sited independentReviewNote:
    same-agent critical judge second/third pass (depth 2/2); NOT independent review independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003319.py
model_file: models/oregon/jackson/models-by-gers/599c8ac6-5463-4a51-a1c2-7a6460da2a9d.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71425031999999
  lat: 42.196548459999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000005000000cce8ec09b7ad5ec0c394ede8241945406f62ed94b3ad5ec0782634492c194540031c8c22b5ad5ec0305a91e22d19454060a28b97b8ad5ec07bc84a8226194540cce8ec09b7ad5ec0c394ede824194540
  bbox:
  - -122.7143916
  - 42.1964389
  - -122.7140858
  - 42.1967128
  index_anchor_offset_m: 3.18
---

# 80003319 — First National Bank, Vaupel Store and Oregon Hotel Buildings

15 S. Pioneer St. and 70 E. Main St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `599c8ac6-5463-4a51-a1c2-7a6460da2a9d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003319.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Bank polygon depth oversize vs 30ft
- No signage lettering

## Judge / review summary

Review verdicts: Verdict: **held** — HELD preserved, do not publish as sited independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review independentReview: recorded (separate agent)
