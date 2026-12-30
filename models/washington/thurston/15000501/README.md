---
nrhp_ref: '15000501'
nrhp_refs_all:
- '15000501'
name: Washington State Library
state: washington
county: Thurston
county_slug: thurston
city: Olympia
address: 415 15th Ave. SE.
gers_id: ea534170-3c1b-4250-9deb-24f3a85632b8
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.3); shipped with quality noted
lon: -122.9049112
lat: 47.0344767
eave_height_m: 11.5
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000501.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000501.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000501
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.3
  scores:
    massing: 3.5
    openings: 3.0
    features: 3.0
    materials: 3.0
    footprint: 4.0
  held_reason: Below pass bar; shipped noted
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-S7 (photos not digitized). Largest:
    Ornament/opening detail simplified vs nomination photo. Fix: No stage-5 change;
    stage-3 candidate passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/thurston/index.yaml
---

# 15000501 — Washington State Library

415 15th Ave. SE., Olympia, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `ea534170-3c1b-4250-9deb-24f3a85632b8`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.9049112, 47.0344767].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7 only; photos not digitized)

Washington State Library Wilkeson sandstone veneer classical rhythmic windows recessed panels base portico columns planters.

Footprint 63.4x20.2m, area 1068.9m2, rectangularity 0.83, u-axis -0.3deg.
Photos NOT digitized — not photo-reviewed.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Ornament/opening detail simplified vs nomination photo
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Nomination Photos PDF not digitized; not photo-reviewed, detail from S7/footprint
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 4.0, mean 3.3
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
