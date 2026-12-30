---
nrhp_ref: '84003568'
nrhp_refs_all:
- '84003568'
name: Nihon Go Gakko
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 1715 S. Tacoma Ave.
gers_id: de166a3a-6cdf-4ad2-84e9-08780f0134c3
status: finished
publishable: true
held_reason: null
lon: -122.4427726
lat: 47.2477274
eave_height_m: 7.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003568.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003568.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003568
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
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Sawtooth roof. Fix: Cross gable/chimneys.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 84003568 — Nihon Go Gakko

1715 S. Tacoma Ave., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `de166a3a-6cdf-4ad2-84e9-08780f0134c3`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4427726, 47.2477274].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: wood clapboard Japanese Language School 3 stories slope, crossed gable sawtooth saltbox, 4 chimneys, Palladian window entry pavilion. Photo streetscape only.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Sawtooth roof
5. Fix loop + re-judge — Cross gable/chimneys

## Gaps / inferred

- Footprint site merged

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Sawtooth roof. Fix: Cross gable/chimneys.
Final scores: {'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.2). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
