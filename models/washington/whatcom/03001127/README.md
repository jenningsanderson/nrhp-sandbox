---
nrhp_ref: '03001127'
nrhp_refs_all:
- '03001127'
name: Immanuel School of Industries--Department of Public Welfare
state: washington
county: Whatcom
county_slug: whatcom
city: Bellingham
address: 1303 Astor St.
gers_id: 0374e685-80d0-42db-9fdb-dac946626e24
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.4894259
lat: 48.7572802
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001127.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001127.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001127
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

# 03001127 — Immanuel School of Industries--Department of Public Welfare

1303 Astor St., Bellingham, Whatcom County, Washington.

Status **held** (ship everything, quality noted). GERS `0374e685-80d0-42db-9fdb-dac946626e24`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4894259, 48.7572802].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Immanuel School hip wide boxed eaves 2st side projection gable chimneys multiple entries.

Footprint 23.2x15.9m, area 333.3m2, rectangularity 0.9, u-axis -44.0deg.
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
