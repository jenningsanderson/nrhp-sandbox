---
nrhp_ref: 08001201
nrhp_refs_all:
- 08001201
name: Reiman, Samuel and Katherine, House
state: washington
county: Grant
county_slug: grant
city: Quincy
address: 415 F. St. SW.
gers_id: 0edbb150-fd77-453d-a3f8-f7d3bdd87f42
status: finished
publishable: true
held_reason: null
lon: -119.8609257
lat: 47.233713
eave_height_m: 6.0
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001201.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001201.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001201
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.3
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Addition/windmill. Fix: House+addition
    vs photo.'
sculpt: sculpt.py
index: models/washington/grant/index.yaml
---

# 08001201 — Reiman, Samuel and Katherine, House

415 F. St. SW., Quincy, Grant County, Washington.

Status **finished** (ship everything, quality noted). GERS `0edbb150-fd77-453d-a3f8-f7d3bdd87f42`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.8609257, 47.233713].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 2-story wood Late Victorian weatherboard raised foundation six steps. Photo: hip roof house bay entry porch side addition windmill excluded.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Addition/windmill
5. Fix loop + re-judge — House+addition vs photo

## Gaps / inferred

- Footprint includes addition; house centred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Addition/windmill. Fix: House+addition vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 3.0} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
