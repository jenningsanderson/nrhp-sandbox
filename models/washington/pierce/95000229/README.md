---
nrhp_ref: '95000229'
nrhp_refs_all:
- '95000229'
name: House at 802--804 South G Street
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 802--804 S. G St.
gers_id: d3dd7efe-6f1c-4342-9664-94a55a9de404
status: finished
publishable: true
held_reason: null
lon: -122.4469009
lat: 47.2554981
eave_height_m: 6.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000229.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000229.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000229
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.4
  scores:
    massing: 3.0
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
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Hip vs gable read. Fix: Dormers/porch vs
    photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 95000229 — House at 802--804 South G Street

802--804 S. G St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `d3dd7efe-6f1c-4342-9664-94a55a9de404`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4469009, 47.2554981].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo+S7 cached house form.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Hip vs gable read
5. Fix loop + re-judge — Dormers/porch vs photo

## Gaps / inferred

- Ornament simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Hip vs gable read. Fix: Dormers/porch vs photo.
Final scores: {'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
