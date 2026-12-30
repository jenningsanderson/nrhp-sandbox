---
nrhp_ref: '70000641'
nrhp_refs_all:
- '70000641'
name: Starrett House
state: washington
county: Jefferson
county_slug: jefferson
city: Port Townsend
address: 744 Clay St.
gers_id: 6bf63991-824c-40bd-93b9-a67681cf5a86
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.7579653
lat: 48.117826
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000641.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000641.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000641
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
index: models/washington/jefferson/index.yaml
---

# 70000641 — Starrett House

744 Clay St., Port Townsend, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `6bf63991-824c-40bd-93b9-a67681cf5a86`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7579653, 48.117826].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Starrett Carpenter Gothic tower dome 8 little gables widow's walk gable ornaments star/sunrise.

Footprint 19.0x14.5m, area 218.7m2, rectangularity 0.79, u-axis -57.1deg.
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
