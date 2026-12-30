---
nrhp_ref: '82004212'
nrhp_refs_all:
- '82004212'
name: Pasco Carnegie Library
state: washington
county: Franklin
county_slug: franklin
city: Pasco
address: 305 N. 4th St.
gers_id: efffaea0-eca7-4b38-b26e-e516328dba90
status: finished
publishable: true
held_reason: null
lon: -119.0930793
lat: 46.2327974
eave_height_m: 6.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004212.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004212.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004212
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.4
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Central bay/parapet read. Fix: Projecting
    bay retained, steps to raised entry.'
sculpt: sculpt.py
index: models/washington/franklin/index.yaml
---

# 82004212 — Pasco Carnegie Library

305 N. 4th St., Pasco, Franklin County, Washington.

Status **finished** (ship everything, quality noted). GERS `efffaea0-eca7-4b38-b26e-e516328dba90`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.0930793, 46.2327974].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: Mission stucco, gable parapet ends, west projecting central bay parapet, U-tile roof. Photo: arched entry exterior stair, grouped windows, raised basement.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Central bay/parapet read
5. Fix loop + re-judge — Projecting bay retained, steps to raised entry

## Gaps / inferred

- Parapet ends simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Central bay/parapet read. Fix: Projecting bay retained, steps to raised entry.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
