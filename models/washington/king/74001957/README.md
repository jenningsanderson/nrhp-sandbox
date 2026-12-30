---
nrhp_ref: '74001957'
nrhp_refs_all:
- '74001957'
name: Bell Apartments
state: washington
county: King
county_slug: king
city: Seattle
address: 2326 1st Ave.
gers_id: 67a90057-09ef-4ddd-bad5-a78a7fca5f5a
status: finished
publishable: true
held_reason: null
lon: -122.34722535714286
lat: 47.61411527142857
eave_height_m: 18.0
total_height_m: 22.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001957.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001957.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001957
  review: pipeline/manual-review/74001957-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/74001957.py
model_file: models/washington/king/models-by-gers/67a90057-09ef-4ddd-bad5-a78a7fca5f5a.gltf
index: models/washington/king/index.yaml
anchor:
  lon: -122.34722535714286
  lat: 47.61411527142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:wa-2026-12-16.0/overture-washington-buildings.json
  footprint_wkb_hex: 010300000001000000070000001980fc5b38965ec043a8f7f994ce4740692fec7a33965ec02d1fee8f9cce4740efbb332438965ec006a7f402a2ce474031abc14538965ec0fb40f2cea1ce47400a3664f23c965ec00a21318b9ace47406a6caf053d965ec01c30fe6c9ace47401980fc5b38965ec043a8f7f994ce4740
  bbox:
  - -122.3474745
  - 47.6139214
  - -122.3468921
  - 47.6143192
  index_anchor_offset_m: 0.0
---

# 74001957 — Bell Apartments

2326 1st Ave., Seattle, King County, Washington.

Status **finished**. GERS `67a90057-09ef-4ddd-bad5-a78a7fca5f5a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001957.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture height 29.1m/floors5 rejected vs 4-story text; eave inferred 18m
- Side/rear elevations undocumented, plain arched rows inferred

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
