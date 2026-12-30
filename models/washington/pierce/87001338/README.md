---
nrhp_ref: '87001338'
nrhp_refs_all:
- '87001338'
name: Longmire Buildings
state: washington
county: Pierce
county_slug: pierce
city: Mount Rainier National Park
address: Longmire
gers_id: ceebe92e-bdc9-4c5e-b8ad-c7a1d9684a19
status: finished
publishable: true
held_reason: null
lon: -121.8117487
lat: 46.7501781
eave_height_m: 6.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001338.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001338.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001338
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.4
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Complex. Fix: Porch lodge vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 87001338 — Longmire Buildings

Longmire, Mount Rainier National Park, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `ceebe92e-bdc9-4c5e-b8ad-c7a1d9684a19`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-121.8117487, 46.7501781].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Longmire rustic stone/wood lodge 2-story porch. S7 cached; multiple buildings.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Complex
5. Fix loop + re-judge — Porch lodge vs photo

## Gaps / inferred

- Complex unified; footprint fill 0.61

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Complex. Fix: Porch lodge vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
