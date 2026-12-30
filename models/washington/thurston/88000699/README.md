---
nrhp_ref: '88000699'
nrhp_refs_all:
- '88000699'
name: Union Mills Superintendent's House
state: washington
county: Thurston
county_slug: thurston
city: Olympia
address: 7716 Union Mills Rd.
gers_id: 1447cdad-7feb-4ab8-9240-152f8449fa78
status: held
publishable: false
held_reason: Footprint 47m2 11x4m too small/narrow for house.
lon: -122.7748474
lat: 47.0329117
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000699.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000699.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000699
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.02
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 2.6
  held_reason: Footprint 47m2 11x4m too small/narrow for house.
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint 47m2 11x4m too small/narrow for house.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Footprint
    47m2 11x4m too small/narrow for house.. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/thurston/index.yaml
---

# 88000699 — Union Mills Superintendent's House

7716 Union Mills Rd., Olympia, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `1447cdad-7feb-4ab8-9240-152f8449fa78`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7748474, 47.0329117].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Union Mills Superintendent 1.5st Dutch Colonial cross-gable bellcast gambrel wide overhangs central chimney drop siding/shingle gables recessed SW porch turned posts.

Footprint 10.7x4.4m, area 47.4m2, rectangularity 1.0, u-axis -30.6deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Footprint 47m2 11x4m too small/narrow for house.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Footprint 47m2 11x4m too small/narrow for house.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.6, mean 3.02
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
