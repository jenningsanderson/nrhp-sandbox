---
nrhp_ref: '100002940'
nrhp_refs_all:
- '100002940'
name: Ebenezer Congregational Church
state: washington
county: Mason
county_slug: mason
city: Allyn
address: 18500 WA 3
gers_id: 5d6aed33-8391-438d-9143-a20797b96a6a
status: finished
publishable: true
held_reason: null
lon: -122.8285068
lat: 47.3840182
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002940.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002940.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002940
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
  footprint_mismatch: Footprint 132m2 vs S7 plan 61m2.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Text-only; footprint vs S7 plan. Fix: S7
    30x22ft plan + SE steeple kept.'
sculpt: sculpt.py
index: models/washington/mason/index.yaml
---

# 100002940 — Ebenezer Congregational Church

18500 WA 3, Allyn, Mason County, Washington.

Status **finished** (ship everything, quality noted). GERS `5d6aed33-8391-438d-9143-a20797b96a6a`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.8285068, 47.3840182].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 text-only (photos not digitized): 1-story wood Gothic Revival 30x22ft, shiplap, cedar gable, SE steeple open belfry pyramidal roof, 3-over-1 windows.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Text-only; footprint vs S7 plan
5. Fix loop + re-judge — S7 30x22ft plan + SE steeple kept

## Gaps / inferred

- Text-only, not photo-reviewed
- Footprint larger than S7 plan; S7 dims used

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Text-only; footprint vs S7 plan. Fix: S7 30x22ft plan + SE steeple kept.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
