---
nrhp_ref: '100012445'
nrhp_refs_all:
- '100012445'
name: Schooner SUVA
state: washington
county: Island
county_slug: island
city: Coupeville
address: Coupeville Wharf at 24 Front Street
gers_id: b2789882-e069-4ed5-a8d0-7c6d83a7b379
status: finished
publishable: true
held_reason: null
lon: -122.688033
lat: 48.2213525
eave_height_m: 1.2
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012445.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012445.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012445
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.5
  scores:
    massing: 2.5
    openings: 2.0
    features: 3.0
    materials: 2.5
    footprint: 2.5
  held_reason: null
  iterations: 5
  confidence: low
  provisional: true
  footprint_mismatch: Vessel on wharf footprint.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: No sources, vessel. Fix: Hull/masts silhouette
    only.'
sculpt: sculpt.py
index: models/washington/island/index.yaml
---

# 100012445 — Schooner SUVA

Coupeville Wharf at 24 Front Street, Coupeville, Island County, Washington.

Status **finished** (ship everything, quality noted). GERS `b2789882-e069-4ed5-a8d0-7c6d83a7b379`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.688033, 48.2213525].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Schooner object at wharf, not digitized text/photos. Simplified hull/cabin/two masts centred on footprint azimuth, labelled inference.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: No sources, vessel
5. Fix loop + re-judge — Hull/masts silhouette only

## Gaps / inferred

- No sources digitized; vessel simplified
- Sails/rigging omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: No sources, vessel. Fix: Hull/masts silhouette only.
Final scores: {'massing': 2.5, 'openings': 2.0, 'features': 3.0, 'materials': 2.5, 'footprint': 2.5} (mean 2.5). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
