---
nrhp_ref: '92000664'
nrhp_refs_all:
- '92000664'
name: Sweeney, Dr. Charles T. and Mary, House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 2336 Table Rock Rd.
gers_id: f9e80d1f-dbe8-4c93-a614-a9e49ca3efb3
status: finished
publishable: true
held_reason: null
lon: -122.88464118571427
lat: 42.352115271428566
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000664.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000664.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000664
  review: pipeline/manual-review/92000664-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held (DEMOTED
    publishable->held by reviewer) independentReviewNote: same-agent critical judge second/third pass
    (depth 2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/92000664.py
model_file: models/oregon/jackson/models-by-gers/f9e80d1f-dbe8-4c93-a614-a9e49ca3efb3.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.88464118571427
  lat: 42.352115271428566
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000007000000383a9d1a9eb85ec0fcfecd8b132d454031a53f459fb85ec0f6419605132d4540614381889eb85ec06f0ed76a0f2d4540e56f8cae9cb85ec08764123f102d4540e510cc2c9db85ec002f04fa9122d454068791edc9db85ec05c97755a122d4540383a9d1a9eb85ec0fcfecd8b132d4540
  bbox:
  - -122.8847211
  - 42.352033
  - -122.8845631
  - 42.352159
  index_anchor_offset_m: 2.32
---

# 92000664 — Sweeney, Dr. Charles T. and Mary, House

2336 Table Rock Rd., Medford, Jackson County, Oregon.

Status **finished**. GERS `f9e80d1f-dbe8-4c93-a614-a9e49ca3efb3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000664.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Alcove merged in polygon
- Bullseye dormers simplified

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held (DEMOTED publishable->held by reviewer) independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review
