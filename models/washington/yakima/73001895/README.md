---
nrhp_ref: '73001895'
nrhp_refs_all:
- '73001895'
name: Capitol Theatre
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 19 S. 3rd St.
gers_id: 35079d23-830b-4a86-8e45-e71e55a0baa9
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -120.5021283
lat: 46.6024302
eave_height_m: 15.5
total_height_m: 16.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001895.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001895.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001895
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
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Facade/marquee
    on long side; photo facade is short end. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 73001895 — Capitol Theatre

19 S. 3rd St., Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `35079d23-830b-4a86-8e45-e71e55a0baa9`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.5021283, 46.6024302].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Capitol Theatre patterned brick, terra-cotta entablature/quoins, 5 niches front, marquee, auditorium volume.

Footprint 70.3x30.5m, area 2098.3m2, rectangularity 0.98, u-axis 17.7deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Facade/marquee on long side; photo facade is short end
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
