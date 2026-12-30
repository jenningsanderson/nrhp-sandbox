---
nrhp_ref: '91000190'
nrhp_refs_all:
- '91000190'
name: White River Patrol Cabin
state: washington
county: Pierce
county_slug: pierce
city: White River Entrance
address: Mt. Rainier National Park
gers_id: 68d2b3dc-3326-4cce-8da1-a6fd5ce5137c
status: finished
publishable: true
held_reason: null
lon: -121.6388139
lat: 46.9024402
eave_height_m: 2.8
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000190.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000190.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000190
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.7
  scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Photos not digitized cabin. Fix: Inferred.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 91000190 — White River Patrol Cabin

Mt. Rainier National Park, White River Entrance, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `68d2b3dc-3326-4cce-8da1-a6fd5ce5137c`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-121.6388139, 46.9024402].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 cached, photos not digitized; NPS patrol cabin inferred labelled.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Photos not digitized cabin
5. Fix loop + re-judge — Inferred

## Gaps / inferred

- Photos not digitized

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Photos not digitized cabin. Fix: Inferred.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 3.5} (mean 2.7). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
