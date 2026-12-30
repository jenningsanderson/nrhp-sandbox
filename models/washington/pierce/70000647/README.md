---
nrhp_ref: '70000647'
nrhp_refs_all:
- '70000647'
name: Fort Nisqually Granary and Factor's House
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: Point Defiance Park
gers_id: cdd0c6c2-80f4-438a-887d-00c557d63ee8
status: finished
publishable: true
held_reason: null
lon: -122.5325745
lat: 47.3035314
eave_height_m: 4.2
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000647.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000647.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000647
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.6
  scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Photos not digitized. Fix: Inferred gallery
    form.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 70000647 — Fort Nisqually Granary and Factor's House

Point Defiance Park, Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `cdd0c6c2-80f4-438a-887d-00c557d63ee8`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.5325745, 47.3035314].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 cached, photos not digitized; Factor's House/granary log-era form inferred labelled (gallery porch).

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Photos not digitized
5. Fix loop + re-judge — Inferred gallery form

## Gaps / inferred

- Photos not digitized; two buildings unified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Photos not digitized. Fix: Inferred gallery form.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 3.0} (mean 2.6). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
