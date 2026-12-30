---
nrhp_ref: '83003353'
nrhp_refs_all:
- '83003353'
name: Y.M.C.A. Building
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 714 Market St.
gers_id: 37e6c7e6-f5af-41ef-aca1-418193675549
status: finished
publishable: true
held_reason: null
lon: -122.4427714
lat: 47.2567614
eave_height_m: 17.6
total_height_m: 17.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003353.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003353.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003353
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.5
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: YMCA detail. Fix: Bands/arches vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 83003353 — Y.M.C.A. Building

714 Market St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `37e6c7e6-f5af-41ef-aca1-418193675549`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4427714, 47.2567614].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: YMCA 5-story brick arched windows stone base. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: YMCA detail
5. Fix loop + re-judge — Bands/arches vs photo

## Gaps / inferred

- Detail simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: YMCA detail. Fix: Bands/arches vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
