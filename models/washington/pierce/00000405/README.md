---
nrhp_ref: '00000405'
nrhp_refs_all:
- '00000405'
name: Tacoma Mausoleum
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 5302 S. Junett St.
gers_id: 17e16bea-861f-4610-b4a7-0acec9677b73
status: finished
publishable: true
held_reason: null
lon: -122.4768463
lat: 47.2086939
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000405.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000405.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000405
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
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Mausoleum wings. Fix: Portico vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 00000405 — Tacoma Mausoleum

5302 S. Junett St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `17e16bea-861f-4610-b4a7-0acec9677b73`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4768463, 47.2086939].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Tacoma Mausoleum classical portico columns pediment long wings. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Mausoleum wings
5. Fix loop + re-judge — Portico vs photo

## Gaps / inferred

- Wings simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Mausoleum wings. Fix: Portico vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
