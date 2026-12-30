---
nrhp_ref: '100004345'
nrhp_refs_all:
- '100004345'
name: Munson, Herbert and Barbara House
state: washington
county: Pierce
county_slug: pierce
city: Lakewood
address: 12711 Gravelly Lake Dr. SW
gers_id: 2d0baa5a-7ba6-45fe-8614-b92825392cb0
status: finished
publishable: true
held_reason: null
lon: -122.5329727
lat: 47.1433271
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004345.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004345.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004345
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.5
  scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint: 2.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Photos not digitized house. Fix: Inferred.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 100004345 — Munson, Herbert and Barbara House

12711 Gravelly Lake Dr. SW, Lakewood, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `2d0baa5a-7ba6-45fe-8614-b92825392cb0`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.5329727, 47.1433271].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 cached, photos not digitized; mid-century house form inferred labelled.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Photos not digitized house
5. Fix loop + re-judge — Inferred

## Gaps / inferred

- Photos not digitized; footprint fill 0.48

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Photos not digitized house. Fix: Inferred.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 2.5} (mean 2.5). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
