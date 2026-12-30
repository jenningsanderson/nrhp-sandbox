---
nrhp_ref: '82004210'
nrhp_refs_all:
- '82004210'
name: Curlew Bridge
state: washington
county: Ferry
county_slug: ferry
city: Curlew
address: Spans Kettle River
gers_id: 049d2916-e0a6-4b4d-93df-8a83626a8815
status: finished
publishable: true
held_reason: null
lon: -118.6003218
lat: 48.8848505
eave_height_m: 1.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004210.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004210.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004210
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.0
  scores:
    massing: 3.5
    openings: 2.5
    features: 3.5
    materials: 3.0
    footprint: 2.5
  held_reason: null
  iterations: 5
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Truss diagonals. Fix: Verticals/chords/deck
    read.'
sculpt: sculpt.py
index: models/washington/ferry/index.yaml
---

# 82004210 — Curlew Bridge

Spans Kettle River, Curlew, Ferry County, Washington.

Status **finished** (ship everything, quality noted). GERS `049d2916-e0a6-4b4d-93df-8a83626a8815`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-118.6003218, 48.8848505].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: steel through-truss bridge over Kettle River, deck, verticals/top chords. S7 text sparse.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Truss diagonals
5. Fix loop + re-judge — Verticals/chords/deck read

## Gaps / inferred

- Truss diagonals simplified to verticals/chords
- Footprint square vs span; span centred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Truss diagonals. Fix: Verticals/chords/deck read.
Final scores: {'massing': 3.5, 'openings': 2.5, 'features': 3.5, 'materials': 3.0, 'footprint': 2.5} (mean 3.0). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
