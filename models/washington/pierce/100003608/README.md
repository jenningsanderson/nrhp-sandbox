---
nrhp_ref: '100003608'
nrhp_refs_all:
- '100003608'
name: Cushman Substation (Boundary Increase and Decrease)
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 1920 N. Adams St.
gers_id: 647552e5-2f32-4214-a4c0-4719f5651d0c
status: finished
publishable: true
held_reason: null
lon: -122.4875299
lat: 47.2670056
eave_height_m: 7.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003608.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003608.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003608
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.7
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 4.5
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Text-only Adams substation. Fix: 5-bay
    pilasters.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 100003608 — Cushman Substation (Boundary Increase and Decrease)

1920 N. Adams St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `647552e5-2f32-4214-a4c0-4719f5651d0c`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4875299, 47.2670056].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: Adams St substation square 2-story concrete flat roof metal monitor, 5 bays pilasters entablature crenulation, steel sash louvered vents. Photos not digitized.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Text-only Adams substation
5. Fix loop + re-judge — 5-bay pilasters

## Gaps / inferred

- Text-only photos

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Text-only Adams substation. Fix: 5-bay pilasters.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5} (mean 3.7). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
