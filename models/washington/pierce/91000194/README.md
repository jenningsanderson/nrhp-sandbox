---
nrhp_ref: '91000194'
nrhp_refs_all:
- '91000194'
name: Shriner Peak Fire Lookout
state: washington
county: Pierce
county_slug: pierce
city: Ohanapecosh
address: Mt. Rainier National Park
gers_id: 9479e4b3-fe07-42c6-ae42-8ad58fca426d
status: finished
publishable: true
held_reason: null
lon: -121.5304873
lat: 46.8136671
eave_height_m: 2.7
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000194.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000194.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000194
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.1
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.0
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Lookout cab. Fix: Cab form.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 91000194 — Shriner Peak Fire Lookout

Mt. Rainier National Park, Ohanapecosh, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `9479e4b3-fe07-42c6-ae42-8ad58fca426d`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-121.5304873, 46.8136671].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7/photos cached; NPS lookout cab form.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Lookout cab
5. Fix loop + re-judge — Cab form

## Gaps / inferred

- Cab detail simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Lookout cab. Fix: Cab form.
Final scores: {'massing': 3.0, 'openings': 3.0, 'features': 3.0, 'materials': 3.0, 'footprint': 3.5} (mean 3.1). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
