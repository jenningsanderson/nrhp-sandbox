---
nrhp_ref: '85001810'
nrhp_refs_all:
- '85001810'
name: Murray, Frederick H., House
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 402 N. Sheridan Ave.
gers_id: 6beb0cb1-2448-403d-a3cc-79498d8995d4
status: finished
publishable: true
held_reason: null
lon: -122.4584291
lat: 47.2587043
eave_height_m: 5.2
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001810.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001810.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001810
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.4
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Steep gables. Fix: Cross gable/base vs
    photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 85001810 — Murray, Frederick H., House

402 N. Sheridan Ave., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `6beb0cb1-2448-403d-a3cc-79498d8995d4`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4584291, 47.2587043].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Shingle house very steep gables stone base dormers porch. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Steep gables
5. Fix loop + re-judge — Cross gable/base vs photo

## Gaps / inferred

- Footprint fill 0.6

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Steep gables. Fix: Cross gable/base vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
