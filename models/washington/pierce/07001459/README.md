---
nrhp_ref: 07001459
nrhp_refs_all:
- 07001459
name: Beutel, Conrad F. & Annie K., House
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 701 N. 10th St.
gers_id: 416c11bb-e171-48a7-a18e-0bca338dff09
status: finished
publishable: true
held_reason: null
lon: -122.4620154
lat: 47.26762
eave_height_m: 7.2
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001459.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001459.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001459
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
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Text-only cross gables. Fix: Cross gables+chimney.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 07001459 — Beutel, Conrad F. & Annie K., House

701 N. 10th St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `416c11bb-e171-48a7-a18e-0bca338dff09`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4620154, 47.26762].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 2.5-story Craftsman front gable cross gables, wide eaves exposed rafter tails braces, shingle siding, large brick chimney main facade, corner bay, wrap porch. Photos not digitized.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Text-only cross gables
5. Fix loop + re-judge — Cross gables+chimney

## Gaps / inferred

- Text-only photos

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Text-only cross gables. Fix: Cross gables+chimney.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
