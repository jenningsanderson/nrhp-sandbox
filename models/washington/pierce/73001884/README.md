---
nrhp_ref: '73001884'
nrhp_refs_all:
- '73001884'
name: Davidson House
state: washington
county: Pierce
county_slug: pierce
city: Steilacoom
address: 1802 Commercial St.
gers_id: 005c8f02-8b79-4703-8e0a-e17677c35db0
status: finished
publishable: true
held_reason: null
lon: -122.5979003
lat: 47.1739126
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001884.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001884.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001884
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
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Porch balcony. Fix: Porch/T-wing vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 73001884 — Davidson House

1802 Commercial St., Steilacoom, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `005c8f02-8b79-4703-8e0a-e17677c35db0`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.5979003, 47.1739126].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 2-story medium-gable T-plan farmhouse single-stack chimneys. Photo: white house 2-level porch balcony.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Porch balcony
5. Fix loop + re-judge — Porch/T-wing vs photo

## Gaps / inferred

- Footprint fill 0.5

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Porch balcony. Fix: Porch/T-wing vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
