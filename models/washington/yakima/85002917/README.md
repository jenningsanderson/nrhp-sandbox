---
nrhp_ref: '85002917'
nrhp_refs_all:
- '85002917'
name: Mabton High School
state: washington
county: Yakima
county_slug: yakima
city: Mabton
address: High School Rd.
gers_id: fe7617a0-6bd8-49ea-9869-7dc5a43fb7bc
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -119.9914008
lat: 46.2121396
eave_height_m: 8.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002917.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002917.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002917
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

# 85002917 — Mabton High School

High School Rd., Mabton, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `fe7617a0-6bd8-49ea-9869-7dc5a43fb7bc`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.9914008, 46.2121396].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Mabton HS 2.5st tan brick hip dormers all slopes N pavilion curvilinear parapet round-arch entry Palladian top.

Footprint 28.4x21.9m, area 621.5m2, rectangularity 1.0, u-axis -0.3deg.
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
