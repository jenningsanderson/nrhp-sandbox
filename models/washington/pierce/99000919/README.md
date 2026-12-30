---
nrhp_ref: '99000919'
nrhp_refs_all:
- '99000919'
name: Annobee Apartments
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 319-323 North I St.
gers_id: f9555165-082f-4582-b150-7b2c89f951e5
status: finished
publishable: true
held_reason: null
lon: -122.4540652
lat: 47.2633682
eave_height_m: 11.8
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000919.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000919.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000919
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.3
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Two-building merge. Fix: Cornice/bands.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 99000919 — Annobee Apartments

319-323 North I St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `f9555165-082f-4582-b150-7b2c89f951e5`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4540652, 47.2633682].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: Italianate brick veneer apartments 3 stories+basement, stucco base brick quoins sheet-metal cornice, symmetrical facade double-hung. Photo: long brick block.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Two-building merge
5. Fix loop + re-judge — Cornice/bands

## Gaps / inferred

- Two buildings unified; footprint fill 0.55

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Two-building merge. Fix: Cornice/bands.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 3.0} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
