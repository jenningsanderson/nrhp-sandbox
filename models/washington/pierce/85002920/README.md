---
nrhp_ref: '85002920'
nrhp_refs_all:
- '85002920'
name: Sprague Building
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 1501--1505 Pacific Ave.
gers_id: 96d57e0f-73e5-4e52-8c2a-a9b40419b9b6
status: finished
publishable: true
held_reason: null
lon: -122.4372367
lat: 47.2490624
eave_height_m: 15.8
total_height_m: 15.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002920.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002920.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002920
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
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Romanesque arches. Fix: Arches/bands vs
    photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 85002920 — Sprague Building

1501--1505 Pacific Ave., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `96d57e0f-73e5-4e52-8c2a-a9b40419b9b6`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4372367, 47.2490624].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Sprague Building 4-story brick Romanesque arched ground floor corner. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Romanesque arches
5. Fix loop + re-judge — Arches/bands vs photo

## Gaps / inferred

- Stone trim simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Romanesque arches. Fix: Arches/bands vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
