---
nrhp_ref: '06000671'
nrhp_refs_all:
- '06000671'
name: National Bank of Tacoma
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 1123 Pacific Ave.
gers_id: 8e40b71d-e12d-45d8-a69c-54de2c61b2ba
status: finished
publishable: true
held_reason: null
lon: -122.4380892
lat: 47.2529103
eave_height_m: 13.4
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000671.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000671.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000671
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.3
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 2.5
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Text-only bank. Fix: S7 plan/bands.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 06000671 — National Bank of Tacoma

1123 Pacific Ave., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `8e40b71d-e12d-45d8-a69c-54de2c61b2ba`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4380892, 47.2529103].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: Italian Renaissance bank 3 stories+basement 50x120ft granite base Wilkeson sandstone concrete. Photos not digitized.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Text-only bank
5. Fix loop + re-judge — S7 plan/bands

## Gaps / inferred

- Text-only photos; footprint merged towers

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Text-only bank. Fix: S7 plan/bands.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
