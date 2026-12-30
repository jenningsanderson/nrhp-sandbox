---
nrhp_ref: '83003349'
nrhp_refs_all:
- '83003349'
name: Haddaway Hall
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 4301 N. Stevens
gers_id: 978484ad-c262-46fe-846f-d76fd88a4176
status: finished
publishable: true
held_reason: null
lon: -122.4949986
lat: 47.2886249
eave_height_m: 9.6
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003349.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003349.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003349
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.1
  scores:
    massing: 3.5
    openings: 3.0
    features: 3.5
    materials: 3.5
    footprint: 2.0
  held_reason: null
  iterations: 5
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Campus footprint. Fix: Gables/dormers/chimneys.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 83003349 — Haddaway Hall

4301 N. Stevens, Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `978484ad-c262-46fe-846f-d76fd88a4176`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4949986, 47.2886249].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: Jacobethan brick manor buttresses sandstone caps half-timber gables, flanking 3-story south gables, 3 dormers, tile roof, arched entry/loggia arcade. Photo: brick gable oriel arched entry.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Campus footprint
5. Fix loop + re-judge — Gables/dormers/chimneys

## Gaps / inferred

- Footprint campus fill 0.29; manor centred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Campus footprint. Fix: Gables/dormers/chimneys.
Final scores: {'massing': 3.5, 'openings': 3.0, 'features': 3.5, 'materials': 3.5, 'footprint': 2.0} (mean 3.1). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
