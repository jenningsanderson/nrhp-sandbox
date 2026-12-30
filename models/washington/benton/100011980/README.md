---
nrhp_ref: '100011980'
nrhp_refs_all:
- '100011980'
name: Kennewick Fruit & Produce Company Building
state: washington
county: Benton
county_slug: benton
city: Kennewick
address: 215 West Canal Drive
gers_id: bc5f0847-9bc4-48d8-86f7-30d5ca70bcf8
status: finished
publishable: true
held_reason: null
lon: -119.1208007
lat: 46.2099014
eave_height_m: 6.4
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011980.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011980.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011980
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.8
  scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint: 4.0
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: No sources. Fix: None; inferred warehouse.'
sculpt: sculpt.py
index: models/washington/benton/index.yaml
---

# 100011980 — Kennewick Fruit & Produce Company Building

215 West Canal Drive, Kennewick, Benton County, Washington.

Status **finished** (ship everything, quality noted). GERS `bc5f0847-9bc4-48d8-86f7-30d5ca70bcf8`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.1208007, 46.2099014].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

NOT DIGITIZED. Footprint long warehouse 36x16m, brick commercial form inferred labelled.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: No sources
5. Fix loop + re-judge — None; inferred warehouse

## Gaps / inferred

- No sources; inferred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: No sources. Fix: None; inferred warehouse.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 4.0} (mean 2.8). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
