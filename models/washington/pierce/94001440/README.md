---
nrhp_ref: '94001440'
nrhp_refs_all:
- '94001440'
name: Christ Episcopal Church
state: washington
county: Pierce
county_slug: pierce
city: Puyallup
address: 210 Fifth St. SW.
gers_id: 8aeb8d18-f4aa-43ce-b6ea-d2362a791b94
status: finished
publishable: true
held_reason: null
lon: -122.2992621
lat: 47.190724
eave_height_m: 6.2
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001440.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001440.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001440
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
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Half-timber/rose. Fix: Steep gable+tower
    vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 94001440 — Christ Episcopal Church

210 Fifth St. SW., Puyallup, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `8aeb8d18-f4aa-43ce-b6ea-d2362a791b94`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.2992621, 47.190724].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: Tudor Revival brick/stucco church half-timbered gables bargeboards rose window north, steep asphalt roof, cross-gable addition, bell tower copper. Photo: steep roof half-timber gable.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Half-timber/rose
5. Fix loop + re-judge — Steep gable+tower vs photo

## Gaps / inferred

- Rose window simplified; footprint includes additions

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Half-timber/rose. Fix: Steep gable+tower vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
