---
nrhp_ref: '86000966'
nrhp_refs_all:
- '86000966'
name: Fire Station No. 10
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 7247 S. Park Ave.
gers_id: d4803977-39b5-48a0-a8bc-91ae4d8efc91
status: finished
publishable: true
held_reason: null
lon: -122.4415651
lat: 47.1903337
eave_height_m: 3.8
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000966.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000966.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000966
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.5
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Craftsman station. Fix: Gable cupola vs
    photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 86000966 — Fire Station No. 10

7247 S. Park Ave., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `d4803977-39b5-48a0-a8bc-91ae4d8efc91`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4415651, 47.1903337].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo+S7 cached: fire station apparatus bays, form/materials from photo.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Craftsman station
5. Fix loop + re-judge — Gable cupola vs photo

## Gaps / inferred

- Apparatus doors as storefront glazing; signage omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Craftsman station. Fix: Gable cupola vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
