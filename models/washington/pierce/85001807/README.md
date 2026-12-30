---
nrhp_ref: '85001807'
nrhp_refs_all:
- '85001807'
name: Yuncker, John F., House
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 519 S. G St.
gers_id: e24d4946-d619-491b-bdcd-65f73ec78417
status: finished
publishable: true
held_reason: null
lon: -122.4466827
lat: 47.2581443
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001807.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001807.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001807
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.5
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Queen Anne ornament. Fix: Porch/gable vs
    photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 85001807 — Yuncker, John F., House

519 S. G St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `e24d4946-d619-491b-bdcd-65f73ec78417`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4466827, 47.2581443].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Yuncker Queen Anne front gable round window 2-level porch. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Queen Anne ornament
5. Fix loop + re-judge — Porch/gable vs photo

## Gaps / inferred

- Ornament simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Queen Anne ornament. Fix: Porch/gable vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
