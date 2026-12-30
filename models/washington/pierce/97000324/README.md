---
nrhp_ref: '97000324'
nrhp_refs_all:
- '97000324'
name: Dieringer School
state: washington
county: Pierce
county_slug: pierce
city: Sumner
address: 1808 E. Valley Hwy.
gers_id: 6ccfe381-b0dc-49ab-9cf4-d123a58fd4ab
status: finished
publishable: true
held_reason: null
lon: -122.2267345
lat: 47.2407654
eave_height_m: 4.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000324.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000324.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000324
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.2
  scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 2.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Campus. Fix: Main block+stack.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 97000324 — Dieringer School

1808 E. Valley Hwy., Sumner, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `6ccfe381-b0dc-49ab-9cf4-d123a58fd4ab`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.2267345, 47.2407654].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: low brick school long block tall chimney stack, smaller gable building. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Campus
5. Fix loop + re-judge — Main block+stack

## Gaps / inferred

- Campus footprint; main block centred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Campus. Fix: Main block+stack.
Final scores: {'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.2). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
