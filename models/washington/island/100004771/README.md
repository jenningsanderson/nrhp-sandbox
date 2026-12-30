---
nrhp_ref: '100004771'
nrhp_refs_all:
- '100004771'
name: Deception Pass State Park-Cornet Bay Incinerator
state: washington
county: Island
county_slug: island
city: Oak Harbor
address: 41020 WA 20
gers_id: 692161fd-3c10-46a5-b5d4-bf59b69b99dc
status: finished
publishable: true
held_reason: null
lon: -122.6457427
lat: 48.3940858
eave_height_m: 2.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004771.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004771.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004771
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.8
  scores:
    massing: 3.0
    openings: 2.5
    features: 3.0
    materials: 3.5
    footprint: 2.0
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint 354m2 includes site works.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Text-only structure, site footprint. Fix:
    Chimney/cap/firebox door per S7.'
sculpt: sculpt.py
index: models/washington/island/index.yaml
---

# 100004771 — Deception Pass State Park-Cornet Bay Incinerator

41020 WA 20, Oak Harbor, Island County, Washington.

Status **finished** (ship everything, quality noted). GERS `692161fd-3c10-46a5-b5d4-bf59b69b99dc`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.6457427, 48.3940858].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 text-only: granite stone incinerator, concrete foundation/cap, fire-brick gothic firebox, chimney north end larger than box, cast iron doors, stone retaining wall/truck flat. Structure.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Text-only structure, site footprint
5. Fix loop + re-judge — Chimney/cap/firebox door per S7

## Gaps / inferred

- Photos not digitized; text-only
- Footprint includes retaining wall/flat; structure modelled centred, fit low

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Text-only structure, site footprint. Fix: Chimney/cap/firebox door per S7.
Final scores: {'massing': 3.0, 'openings': 2.5, 'features': 3.0, 'materials': 3.5, 'footprint': 2.0} (mean 2.8). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
