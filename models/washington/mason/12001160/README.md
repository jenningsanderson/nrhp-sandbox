---
nrhp_ref: '12001160'
nrhp_refs_all:
- '12001160'
name: Mason County Courthouse
state: washington
county: Mason
county_slug: mason
city: Shelton
address: 419 N. 4th St.
gers_id: e103f16a-8503-428b-81b3-306e8d90f09a
status: finished
publishable: true
held_reason: null
lon: -123.1037889
lat: 47.2159269
eave_height_m: 12.6
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12001160.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12001160.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12001160
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.4
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Text-only Beaux Arts detail. Fix: Bands/parapet/jail
    wing per S7.'
sculpt: sculpt.py
index: models/washington/mason/index.yaml
---

# 12001160 — Mason County Courthouse

419 N. 4th St., Shelton, Mason County, Washington.

Status **finished** (ship everything, quality noted). GERS `e103f16a-8503-428b-81b3-306e8d90f09a`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-123.1037889, 47.2159269].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 text-only: 1930 3-story Beaux Arts concrete frame, sandstone, parapet low-slope roof, smaller third floor, 1983 jail addition south.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Text-only Beaux Arts detail
5. Fix loop + re-judge — Bands/parapet/jail wing per S7

## Gaps / inferred

- Text-only
- Ornament/portico plain inferred; third-floor setback simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Text-only Beaux Arts detail. Fix: Bands/parapet/jail wing per S7.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 3.5} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
