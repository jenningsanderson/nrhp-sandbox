---
nrhp_ref: '87000056'
nrhp_refs_all:
- '87000056'
name: Grandview Herald Building
state: washington
county: Yakima
county_slug: yakima
city: Grandview
address: 107 Division St.
gers_id: 806b77ea-6d35-4ba7-8544-20e72d9842f6
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -119.9016891
lat: 46.2557208
eave_height_m: 4.6
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000056.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000056.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000056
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
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Ornament/opening
    detail simplified vs nomination photo. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 87000056 — Grandview Herald Building

107 Division St., Grandview, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `806b77ea-6d35-4ba7-8544-20e72d9842f6`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.9016891, 46.2557208].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Grandview Herald 1st commercial flat parapet storefront bays.

Footprint 17.7x13.5m, area 238.3m2, rectangularity 1.0, u-axis 89.9deg.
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
