---
nrhp_ref: '79002552'
nrhp_refs_all:
- '79002552'
name: Red Shield Inn
state: washington
county: Pierce
county_slug: pierce
city: Fort Lewis
address: Main St.
gers_id: 4538adef-50e9-44ca-becf-9b5201586f20
status: finished
publishable: true
held_reason: null
lon: -122.6015746
lat: 47.0970672
eave_height_m: 7.2
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002552.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002552.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002552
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
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Inn footprint. Fix: Gables/porch vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 79002552 — Red Shield Inn

Main St., Fort Lewis, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `4538adef-50e9-44ca-becf-9b5201586f20`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.6015746, 47.0970672].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Red Shield Inn long rustic lodge steep gables porch. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Inn footprint
5. Fix loop + re-judge — Gables/porch vs photo

## Gaps / inferred

- Footprint fill 0.42

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Inn footprint. Fix: Gables/porch vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.0} (mean 3.2). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
