---
nrhp_ref: '82004209'
nrhp_refs_all:
- '82004209'
name: Lutheran St. Paul's Kirche
state: washington
county: Douglas
county_slug: douglas
city: Douglas
address: Lake Ave.
gers_id: 12a6f574-a54c-4c56-9c11-1aab8e1c95c4
status: finished
publishable: true
held_reason: null
lon: -120.0048115
lat: 47.6224009
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004209.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004209.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004209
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
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Steeple tiers. Fix: Tall spire tower verified
    vs photo.'
sculpt: sculpt.py
index: models/washington/douglas/index.yaml
---

# 82004209 — Lutheran St. Paul's Kirche

Lake Ave., Douglas, Douglas County, Washington.

Status **finished** (ship everything, quality noted). GERS `12a6f574-a54c-4c56-9c11-1aab8e1c95c4`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.0048115, 47.6224009].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: frame church projecting central bell tower/steeple, longitudinal plan steep gable returned eaves wood shingles. Photo: white church tall tiered steeple cross, arched windows, entry stairs.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Steeple tiers
5. Fix loop + re-judge — Tall spire tower verified vs photo

## Gaps / inferred

- Footprint fill 0.51; nave centred
- Cross simplified/omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Steeple tiers. Fix: Tall spire tower verified vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
