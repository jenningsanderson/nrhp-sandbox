---
nrhp_ref: '100003256'
nrhp_refs_all:
- '100003256'
name: Adams County Courthouse
state: washington
county: Adams
county_slug: adams
city: Ritzville
address: 210 W. Broadway Ave.
gers_id: f6d14d2b-ab61-45b2-9a1f-39c98df25266
status: finished
publishable: true
held_reason: null
lon: -118.3828196
lat: 47.127442
eave_height_m: 11.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003256.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003256.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003256
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.8
  scores:
    massing: 3.0
    openings: 3.0
    features: 2.5
    materials: 3.0
    footprint: 2.5
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Partial sources. Fix: Moderne block inferred.'
sculpt: sculpt.py
index: models/washington/adams/index.yaml
---

# 100003256 — Adams County Courthouse

210 W. Broadway Ave., Ritzville, Adams County, Washington.

Status **finished** (ship everything, quality noted). GERS `f6d14d2b-ab61-45b2-9a1f-39c98df25266`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-118.3828196, 47.127442].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 partial: Moderne courthouse; photos not digitized. Plain moderne block from footprint/name labelled inference.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Partial sources
5. Fix loop + re-judge — Moderne block inferred

## Gaps / inferred

- Photos not digitized; detail inferred
- Footprint fill 0.41 complex

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Partial sources. Fix: Moderne block inferred.
Final scores: {'massing': 3.0, 'openings': 3.0, 'features': 2.5, 'materials': 3.0, 'footprint': 2.5} (mean 2.8). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
