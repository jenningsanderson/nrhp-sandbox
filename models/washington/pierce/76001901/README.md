---
nrhp_ref: '76001901'
nrhp_refs_all:
- '76001901'
name: Northern Pacific Office Building
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: NE corner of 7th St. and Pacific Ave.
gers_id: 5a8c1158-5a40-4065-aacc-e40706c9539e
status: finished
publishable: true
held_reason: null
lon: -122.4393173
lat: 47.2576311
eave_height_m: 13.6
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001901.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001901.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001901
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.5
  scores:
    massing: 3.5
    openings: 3.5
    features: 4.0
    materials: 3.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Round tower. Fix: Cylinder/lantern vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 76001901 — Northern Pacific Office Building

NE corner of 7th St. and Pacific Ave., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `5a8c1158-5a40-4065-aacc-e40706c9539e`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4393173, 47.2576311].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7/photo: 3-story brick/stucco/stone HQ 4-story cylindrical tower north lantern, bracketed entablature ashlar foundation. Photo: round tower.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Round tower
5. Fix loop + re-judge — Cylinder/lantern vs photo

## Gaps / inferred

- Curved intermediate simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Round tower. Fix: Cylinder/lantern vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 4.0, 'materials': 3.5, 'footprint': 3.0} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
