---
nrhp_ref: '82004283'
nrhp_refs_all:
- '82004283'
name: Thornewood
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 8601, 8307 N. Thorne Lane, SW and 4 Thornewood Lane, SW
gers_id: 49e571fb-8b16-42ac-813f-ee2374dcab49
status: finished
publishable: true
held_reason: null
lon: -122.5514845
lat: 47.1302687
eave_height_m: 9.2
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004283.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004283.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004283
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.2
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 2.0
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Estate footprint. Fix: Gables/chimneys
    vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 82004283 — Thornewood

8601, 8307 N. Thorne Lane, SW and 4 Thornewood Lane, SW, Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `49e571fb-8b16-42ac-813f-ee2374dcab49`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.5514845, 47.1302687].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Thornewood Tudor stone manor long facade gables chimneys dormers. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Estate footprint
5. Fix loop + re-judge — Gables/chimneys vs photo

## Gaps / inferred

- Footprint estate fill 0.31

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Estate footprint. Fix: Gables/chimneys vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.0} (mean 3.2). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
