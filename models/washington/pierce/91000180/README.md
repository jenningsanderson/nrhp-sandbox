---
nrhp_ref: '91000180'
nrhp_refs_all:
- '91000180'
name: Indian Henry's Patrol Cabin
state: washington
county: Pierce
county_slug: pierce
city: Longmire
address: Mt. Rainier National Park
gers_id: 18892afa-81c9-45ca-99f1-81ad8718d005
status: finished
publishable: true
held_reason: null
lon: -121.8402732
lat: 46.794167
eave_height_m: 2.8
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000180.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000180.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000180
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.6
  scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Photos not digitized cabin. Fix: Inferred
    cabin.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 91000180 — Indian Henry's Patrol Cabin

Mt. Rainier National Park, Longmire, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `18892afa-81c9-45ca-99f1-81ad8718d005`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-121.8402732, 46.794167].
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
5. Fix loop + re-judge — Inferred cabin

## Gaps / inferred

- Photos not digitized; footprint fill 0.54

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Photos not digitized cabin. Fix: Inferred cabin.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 3.0} (mean 2.6). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
