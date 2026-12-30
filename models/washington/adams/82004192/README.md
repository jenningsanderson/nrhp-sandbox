---
nrhp_ref: '82004192'
nrhp_refs_all:
- '82004192'
name: Ritzville Carnegie Library
state: washington
county: Adams
county_slug: adams
city: Ritzville
address: 302 W. Main St.
gers_id: 0e415fc8-7d45-4811-9d5c-2f2ae80e1c24
status: finished
publishable: true
held_reason: null
lon: -118.3820414
lat: 47.1262865
eave_height_m: 5.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004192.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004192.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004192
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
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: False gable/columns. Fix: False gable+Doric
    verified.'
sculpt: sculpt.py
index: models/washington/adams/index.yaml
---

# 82004192 — Ritzville Carnegie Library

302 W. Main St., Ritzville, Adams County, Washington.

Status **finished** (ship everything, quality noted). GERS `0e415fc8-7d45-4811-9d5c-2f2ae80e1c24`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-118.3820414, 47.1262865].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: Carnegie symmetrical facade entry flanked Doric columns two large windows, false gable above flat roof parapet. Photo: 1-story brick library arched windows.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: False gable/columns
5. Fix loop + re-judge — False gable+Doric verified

## Gaps / inferred

- Footprint fill 0.49; plan centred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: False gable/columns. Fix: False gable+Doric verified.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
