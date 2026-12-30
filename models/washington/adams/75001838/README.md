---
nrhp_ref: '75001838'
nrhp_refs_all:
- '75001838'
name: Burroughs, Dr. Frank R., House
state: washington
county: Adams
county_slug: adams
city: Ritzville
address: 408 Main St.
gers_id: 1e004af9-dcb4-4ddf-9fc4-f822634442af
status: finished
publishable: true
held_reason: null
lon: -118.384069
lat: 47.1245065
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001838.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001838.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001838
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
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Veranda/roof assembly. Fix: Veranda+dormers
    vs photo.'
sculpt: sculpt.py
index: models/washington/adams/index.yaml
---

# 75001838 — Burroughs, Dr. Frank R., House

408 Main St., Ritzville, Adams County, Washington.

Status **finished** (ship everything, quality noted). GERS `1e004af9-dcb4-4ddf-9fc4-f822634442af`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-118.384069, 47.1245065].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 2-story frame 40x30ft, clapboard lower shingle upper, veranda two sides Tuscan columns pedestals boxed cornice, gables three sides hip fourth bellcast cross gable, bay window. Photo: veranda gabled house.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Veranda/roof assembly
5. Fix loop + re-judge — Veranda+dormers vs photo

## Gaps / inferred

- Roof assembly simplified gable+dormers
- Footprint fill 0.51; S7 plan used

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Veranda/roof assembly. Fix: Veranda+dormers vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
