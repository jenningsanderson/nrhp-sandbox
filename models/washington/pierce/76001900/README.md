---
nrhp_ref: '76001900'
nrhp_refs_all:
- '76001900'
name: Ryan House
state: washington
county: Pierce
county_slug: pierce
city: Sumner
address: 1228 Main St.
gers_id: 2e25980e-ff26-49bc-a865-0021bd9a0c6f
status: finished
publishable: true
held_reason: null
lon: -122.2386055
lat: 47.2030612
eave_height_m: 5.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001900.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001900.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001900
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
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: House detail. Fix: Gable/wing vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 76001900 — Ryan House

1228 Main St., Sumner, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `2e25980e-ff26-49bc-a865-0021bd9a0c6f`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.2386055, 47.2030612].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Ryan House front gable porch side wing. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: House detail
5. Fix loop + re-judge — Gable/wing vs photo

## Gaps / inferred

- Footprint fill 0.64

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: House detail. Fix: Gable/wing vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
