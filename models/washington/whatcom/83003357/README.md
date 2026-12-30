---
nrhp_ref: '83003357'
nrhp_refs_all:
- '83003357'
name: Eldridge Homesite and Mansion
state: washington
county: Whatcom
county_slug: whatcom
city: Bellingham
address: 2915 Eldridge Ave.
gers_id: 16289633-02e4-4cff-8c33-33a98da0cfdb
status: held
publishable: false
held_reason: Footprint rect0.60 irregular; bounds model.
lon: -122.5095113
lat: 48.7627066
eave_height_m: 7.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003357.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003357.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003357
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.06
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 2.8
  held_reason: Footprint rect0.60 irregular; bounds model.
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint rect0.60 irregular; bounds model.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Footprint
    rect0.60 irregular; bounds model.. Fix: No stage-5 change; stage-3 candidate passed/held
    as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/whatcom/index.yaml
---

# 83003357 — Eldridge Homesite and Mansion

2915 Eldridge Ave., Bellingham, Whatcom County, Washington.

Status **held** (ship everything, quality noted). GERS `16289633-02e4-4cff-8c33-33a98da0cfdb`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.5095113, 48.7627066].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Eldridge stucco Chateauesque round tower front/east conical bell-cast octagonal tower NW high hip 3 chimneys.

Footprint 32.6x14.1m, area 252.4m2, rectangularity 0.55, u-axis -23.1deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Footprint rect0.60 irregular; bounds model.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Footprint rect0.60 irregular; bounds model.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.8, mean 3.06
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
