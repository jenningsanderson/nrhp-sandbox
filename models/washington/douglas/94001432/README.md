---
nrhp_ref: '94001432'
nrhp_refs_all:
- '94001432'
name: Schmidt, Christian, House
state: washington
county: Douglas
county_slug: douglas
city: Waterville
address: 391 L NW.
gers_id: 2ddd0d67-935d-4de4-9424-1ff7c72851b5
status: finished
publishable: true
held_reason: null
lon: -120.008188
lat: 47.6710488
eave_height_m: 6.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001432.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001432.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001432
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.4
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Farmstead footprint. Fix: House only, wrap
    porch.'
sculpt: sculpt.py
index: models/washington/douglas/index.yaml
---

# 94001432 — Schmidt, Christian, House

391 L NW., Waterville, Douglas County, Washington.

Status **finished** (ship everything, quality noted). GERS `2ddd0d67-935d-4de4-9424-1ff7c72851b5`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.008188, 47.6710488].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: farmhouse 30x40ft 2-story Bungalow full basement, intersecting gables deep soffits dormers, east front gabled wrap porch wood/brick/stucco, Craftsman details. Photo distant snow. Other farm buildings excluded.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Farmstead footprint
5. Fix loop + re-judge — House only, wrap porch

## Gaps / inferred

- Footprint includes farmstead; house only modelled
- Wrap porch simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Farmstead footprint. Fix: House only, wrap porch.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 3.5} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
