---
nrhp_ref: '75001877'
nrhp_refs_all:
- '75001877'
name: Old Capitol Building
state: washington
county: Thurston
county_slug: thurston
city: Olympia
address: 600 block Washington St.
gers_id: d5b31086-080f-4f5b-a05a-67592e01262a
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.1); shipped with quality noted
lon: -122.8995193
lat: 47.0428789
eave_height_m: 11.0
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001877.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001877.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001877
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
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Clock tower
    too thin vs S7 150ft octagonal tower. Fix: Widened octagonal clock tower'
sculpt: sculpt.py
index: models/washington/thurston/index.yaml
---

# 75001877 — Old Capitol Building

600 block Washington St., Olympia, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `d5b31086-080f-4f5b-a05a-67592e01262a`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.8995193, 47.0428789].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Old Capitol rock-faced sandstone 2.5st+daylight basement high hip steel shingles 8 conical turrets/dormers octagonal clock tower 150ft spire clock facets annex.

Footprint 66.5x57.9m, area 2638.1m2, rectangularity 0.68, u-axis -83.8deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Clock tower too thin vs S7 150ft octagonal tower
5. Fix loop + re-judge — Widened octagonal clock tower

## Gaps / inferred

- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0, mean 3.1
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
