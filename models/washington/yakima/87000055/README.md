---
nrhp_ref: '87000055'
nrhp_refs_all:
- '87000055'
name: Cornell Farmstead
state: washington
county: Yakima
county_slug: yakima
city: Grandview
address: Pleasant Rd. and Old Prosser Rd.
gers_id: 7d4f9873-2e60-4283-8524-d840d693b766
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.1); shipped with quality noted
lon: -119.8956684
lat: 46.242953
eave_height_m: 4.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000055.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000055.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000055
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.1
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 3.0
  held_reason: Below pass bar; shipped noted
  iterations: 4
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Ornament/opening
    detail simplified vs nomination photo. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 87000055 — Cornell Farmstead

Pleasant Rd. and Old Prosser Rd., Grandview, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `7d4f9873-2e60-4283-8524-d840d693b766`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.8956684, 46.242953].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

1.5st cross-gambrel cottage clapboard (round barn is separate resource), hip veranda Tuscan columns.

Footprint 9.9x8.1m, area 80.1m2, rectangularity 1.0, u-axis -6.9deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Ornament/opening detail simplified vs nomination photo
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0, mean 3.1
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
