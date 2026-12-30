---
nrhp_ref: '14000612'
nrhp_refs_all:
- '14000612'
name: U.S. Inspection Station--Laurier, Washington
state: washington
county: Ferry
county_slug: ferry
city: Laurier
address: US 395
gers_id: f78abe79-7069-4241-bab6-82f7c07d9774
status: finished
publishable: true
held_reason: null
lon: -118.2242905
lat: 48.9994348
eave_height_m: 4.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000612.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000612.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000612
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
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Garage wings/porte-cochere. Fix: Wings+canopy
    per S7.'
sculpt: sculpt.py
index: models/washington/ferry/index.yaml
---

# 14000612 — U.S. Inspection Station--Laurier, Washington

US 395, Laurier, Ferry County, Washington.

Status **finished** (ship everything, quality noted). GERS `f78abe79-7069-4241-bab6-82f7c07d9774`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-118.2242905, 48.9994348].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 1.5-story side-gable brick Colonial Revival, 1-story 4-bay garage wings hip roofs clapboard, flat porte-cochere pipe columns, three bays centre entry jack arches, shed dormer. Photos not digitized.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Garage wings/porte-cochere
5. Fix loop + re-judge — Wings+canopy per S7

## Gaps / inferred

- Text-only photos
- Footprint fill 0.27; S7 composition centred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Garage wings/porte-cochere. Fix: Wings+canopy per S7.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
