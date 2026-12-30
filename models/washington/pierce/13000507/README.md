---
nrhp_ref: '13000507'
nrhp_refs_all:
- '13000507'
name: Wilkeson Community House
state: washington
county: Pierce
county_slug: pierce
city: Wilkeson
address: 540 Church St.
gers_id: b98f941a-6239-4a16-8f79-7d83323f9ec3
status: finished
publishable: true
held_reason: null
lon: -122.0462901
lat: 47.1041645
eave_height_m: 5.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000507.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000507.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000507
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
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Text-only community house. Fix: Dormers/gym
    S7.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 13000507 — Wilkeson Community House

540 Church St., Wilkeson, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `b98f941a-6239-4a16-8f79-7d83323f9ec3`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.0462901, 47.1041645].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: Craftsman stone community house gable metal/asphalt dormers veranda stone bases end chimneys gym wing weatherboard. Photos not digitized.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Text-only community house
5. Fix loop + re-judge — Dormers/gym S7

## Gaps / inferred

- Text-only photos

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Text-only community house. Fix: Dormers/gym S7.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
