---
nrhp_ref: '72001280'
nrhp_refs_all:
- '72001280'
name: Orr, Nathaniel, House and Orchard
state: washington
county: Pierce
county_slug: pierce
city: Steilacoom
address: 1807 Rainier St.
gers_id: 346ca335-911b-4ee1-80fd-04d18b44cf90
status: finished
publishable: true
held_reason: null
lon: -122.5963757
lat: 47.1730237
eave_height_m: 5.8
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001280.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001280.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001280
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.5
  scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint: 2.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: House not in photo. Fix: Inferred.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 72001280 — Orr, Nathaniel, House and Orchard

1807 Rainier St., Steilacoom, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `346ca335-911b-4ee1-80fd-04d18b44cf90`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.5963757, 47.1730237].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 cached; photo orchard tree only. Pioneer house form inferred labelled.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: House not in photo
5. Fix loop + re-judge — Inferred

## Gaps / inferred

- House not in photo; footprint fill 0.45

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: House not in photo. Fix: Inferred.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 2.5} (mean 2.5). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
