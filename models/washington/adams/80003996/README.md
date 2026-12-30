---
nrhp_ref: '80003996'
nrhp_refs_all:
- '80003996'
name: Greene, Nelson H., House
state: washington
county: Adams
county_slug: adams
city: Ritzville
address: 502 S. Adams St.
gers_id: 70273679-da4a-4cf1-a162-141b2ede98e1
status: finished
publishable: true
held_reason: null
lon: -118.3759411
lat: 47.1227993
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003996.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003996.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003996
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
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Tower/verandah. Fix: Conical tower+verandah
    vs photo.'
sculpt: sculpt.py
index: models/washington/adams/index.yaml
---

# 80003996 — Greene, Nelson H., House

502 S. Adams St., Ritzville, Adams County, Washington.

Status **finished** (ship everything, quality noted). GERS `70273679-da4a-4cf1-a162-141b2ede98e1`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-118.3759411, 47.1227993].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 44x55ft beige brick header bond, clapboard attic, transverse gable bracketed eaves, verandah Ionic columns wrap, semicircular 2.5-story tower conical roof curved glass. Photo: brick house tower verandah.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Tower/verandah
5. Fix loop + re-judge — Conical tower+verandah vs photo

## Gaps / inferred

- Carriage barn excluded
- Gallery/leaded glass simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Tower/verandah. Fix: Conical tower+verandah vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
