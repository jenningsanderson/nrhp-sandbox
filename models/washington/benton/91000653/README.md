---
nrhp_ref: '91000653'
nrhp_refs_all:
- '91000653'
name: US Post Office--Prosser Main
state: washington
county: Benton
county_slug: benton
city: Prosser
address: 1103 Meade Ave.
gers_id: 31b1c5c4-a5db-40bb-add3-09cf5861a5ef
status: finished
publishable: true
held_reason: null
lon: -119.7703941
lat: 46.2042088
eave_height_m: 5.8
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000653.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000653.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000653
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.5
  scores:
    massing: 3.5
    openings: 4.0
    features: 3.5
    materials: 3.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Entry asymmetry/chimney. Fix: Door offset
    east + chimney verified.'
sculpt: sculpt.py
index: models/washington/benton/index.yaml
---

# 91000653 — US Post Office--Prosser Main

1103 Meade Ave., Prosser, Benton County, Washington.

Status **finished** (ship everything, quality noted). GERS `31b1c5c4-a5db-40bb-add3-09cf5861a5ef`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.7703941, 46.2042088].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 1-story raised basement brick Starved Classicism, five bays entry east end, pedimented architrave, water table/belt course, 12-over-12 sash, six bays sides, square brick chimney east corner, loading rear. Photo: brick post office chimney entry arch.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Entry asymmetry/chimney
5. Fix loop + re-judge — Door offset east + chimney verified

## Gaps / inferred

- Footprint fill 0.5; rectangular S7 plan used
- Pediment simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Entry asymmetry/chimney. Fix: Door offset east + chimney verified.
Final scores: {'massing': 3.5, 'openings': 4.0, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
