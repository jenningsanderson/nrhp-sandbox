---
nrhp_ref: '80004012'
nrhp_refs_all:
- '80004012'
name: Black, Alfred L., House
state: washington
county: Whatcom
county_slug: whatcom
city: Bellingham
address: 158 S. Forest St.
gers_id: d67c3bc1-a9ed-47ea-9df4-5b285952faf3
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.4949949
lat: 48.7352194
eave_height_m: 7.4
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004012.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004012.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004012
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
index: models/washington/whatcom/index.yaml
---

# 80004012 — Black, Alfred L., House

158 S. Forest St., Bellingham, Whatcom County, Washington.

Status **held** (ship everything, quality noted). GERS `d67c3bc1-a9ed-47ea-9df4-5b285952faf3`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4949949, 48.7352194].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Black 2.5st Queen Anne/Romanesque sandstone 1st clapboard upper light green 3st turret SW conical cross-gable.

Footprint 23.7x24.1m, area 456.9m2, rectangularity 0.8, u-axis 50.8deg.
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
