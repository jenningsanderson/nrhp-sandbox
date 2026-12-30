---
nrhp_ref: '15000456'
nrhp_refs_all:
- '15000456'
name: Orchard Terrace Apartments
state: washington
county: Whatcom
county_slug: whatcom
city: Bellingham
address: 901 N. Forest St.
gers_id: e58ae414-3a3a-40c0-b030-07ba4291da0b
status: held
publishable: false
held_reason: Six-building complex; matched footprint rect0.58.
lon: -122.4823619
lat: 48.743667
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000456.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000456.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000456
  review: JUDGE.md
quality:
  verdict: HELD
  score: 2.96
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.0
    footprint: 2.8
  held_reason: Six-building complex; matched footprint rect0.58.
  iterations: 4
  confidence: high
  provisional: false
  footprint_mismatch: Six-building complex; matched footprint rect0.58.
  gaps_count: 3
  judge_summary: 'Same-agent critical judge render-vs-S7 (photos not digitized). Largest:
    Six-building complex; matched footprint rect0.58.. Fix: No stage-5 change; stage-3
    candidate passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/whatcom/index.yaml
---

# 15000456 — Orchard Terrace Apartments

901 N. Forest St., Bellingham, Whatcom County, Washington.

Status **held** (ship everything, quality noted). GERS `e58ae414-3a3a-40c0-b030-07ba4291da0b`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4823619, 48.743667].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7 only; photos not digitized)

Orchard Terrace 2st apartments lapped/shingle red brick lower checkerboard gable awnings/trellises; six buildings, matched one.

Footprint 44.6x19.2m, area 498.3m2, rectangularity 0.58, u-axis 56.2deg.
Photos NOT digitized — not photo-reviewed.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Six-building complex; matched footprint rect0.58.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Nomination Photos PDF not digitized; not photo-reviewed, detail from S7/footprint
- Six-building complex; matched footprint rect0.58.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.8, mean 2.96
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
