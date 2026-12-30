---
nrhp_ref: '86000972'
nrhp_refs_all:
- '86000972'
name: Fire Station No. 2
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 2701 S. Tacoma Ave.
gers_id: f11e3427-a2db-4f00-abc5-b30b04803770
status: finished
publishable: true
held_reason: null
lon: -122.4402759
lat: 47.2361108
eave_height_m: 5.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000972.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000972.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000972
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.6
  scores:
    massing: 3.5
    openings: 4.0
    features: 3.5
    materials: 3.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Moderne station. Fix: 3 bays parapet vs
    photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 86000972 — Fire Station No. 2

2701 S. Tacoma Ave., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `f11e3427-a2db-4f00-abc5-b30b04803770`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4402759, 47.2361108].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo+S7 cached: fire station apparatus bays, form/materials from photo.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Moderne station
5. Fix loop + re-judge — 3 bays parapet vs photo

## Gaps / inferred

- Apparatus doors as storefront glazing; signage omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Moderne station. Fix: 3 bays parapet vs photo.
Final scores: {'massing': 3.5, 'openings': 4.0, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.6). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
