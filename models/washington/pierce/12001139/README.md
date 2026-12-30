---
nrhp_ref: '12001139'
nrhp_refs_all:
- '12001139'
name: Puyallup Fish Hatchery
state: washington
county: Pierce
county_slug: pierce
city: Puyallup
address: 1416 14th St., SW.
gers_id: db7538bf-920d-44f3-b9d9-f53d24af8cc1
status: finished
publishable: true
held_reason: null
lon: -122.3141157
lat: 47.1821053
eave_height_m: 3.8
total_height_m: 3.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12001139.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12001139.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12001139
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.7
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 4.5
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Text-only hatchery. Fix: Core/wings S7.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 12001139 — Puyallup Fish Hatchery

1416 14th St., SW., Puyallup, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `db7538bf-920d-44f3-b9d9-f53d24af8cc1`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.3141157, 47.1821053].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: hatchery 7316sf 2-story central core projecting 12ft, 1-story brick wings flat roof wide eaves multi-pane blue glass, concrete. Photos not digitized.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Text-only hatchery
5. Fix loop + re-judge — Core/wings S7

## Gaps / inferred

- Text-only photos

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Text-only hatchery. Fix: Core/wings S7.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5} (mean 3.7). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
