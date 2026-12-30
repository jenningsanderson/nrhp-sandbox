---
nrhp_ref: '95000230'
nrhp_refs_all:
- '95000230'
name: House at 1510 Tacoma Avenue South
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 1510 Tacoma Ave. S.
gers_id: a676336a-c3bf-4f55-b6f4-62ce41f3f9d7
status: finished
publishable: true
held_reason: null
lon: -122.4438524
lat: 47.2481782
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000230.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000230.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000230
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
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: House detail. Fix: Porch/dormer vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 95000230 — House at 1510 Tacoma Avenue South

1510 Tacoma Ave. S., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `a676336a-c3bf-4f55-b6f4-62ce41f3f9d7`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4438524, 47.2481782].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo+S7 cached house form.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: House detail
5. Fix loop + re-judge — Porch/dormer vs photo

## Gaps / inferred

- Ornament simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: House detail. Fix: Porch/dormer vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
