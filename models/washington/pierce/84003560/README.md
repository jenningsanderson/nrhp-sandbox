---
nrhp_ref: '84003560'
nrhp_refs_all:
- '84003560'
name: Ashford House
state: washington
county: Pierce
county_slug: pierce
city: Ashford
address: Off WA 5
gers_id: 4720c39e-b8aa-426e-8f63-98f365b2e657
status: finished
publishable: true
held_reason: null
lon: -122.0250137
lat: 46.7599249
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003560.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003560.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003560
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.3
  scores:
    massing: 3.5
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
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Porch levels/dormers. Fix: Porch+dormers
    vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 84003560 — Ashford House

Off WA 5, Ashford, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `4720c39e-b8aa-426e-8f63-98f365b2e657`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.0250137, 46.7599249].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: large white house steep gable dormers, full-width 2-level porch columns, central gable. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Porch levels/dormers
5. Fix loop + re-judge — Porch+dormers vs photo

## Gaps / inferred

- Footprint fill 0.45; house centred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Porch levels/dormers. Fix: Porch+dormers vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
