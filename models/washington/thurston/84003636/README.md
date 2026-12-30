---
nrhp_ref: '84003636'
nrhp_refs_all:
- '84003636'
name: Tumwater Methodist Church
state: washington
county: Thurston
county_slug: thurston
city: Tumwater
address: 219 W. B St.
gers_id: 695adf3d-c3ac-4569-b1f2-efd8382d3ad0
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.9070639
lat: 47.0141623
eave_height_m: 4.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003636.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003636.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003636
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.4
  scores:
    massing: 3.5
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 4.0
  held_reason: Below pass bar; shipped noted
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Ornament/opening
    detail simplified vs nomination photo. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/thurston/index.yaml
---

# 84003636 — Tumwater Methodist Church

219 W. B St., Tumwater, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `695adf3d-c3ac-4569-b1f2-efd8382d3ad0`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.9070639, 47.0141623].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Tumwater Methodist church original exterior detailing annex imitates scale/materials east view (S7 continuation partial; photo-judged).

Footprint 14.2x23.2m, area 271.3m2, rectangularity 0.82, u-axis -89.0deg.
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

Final scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
