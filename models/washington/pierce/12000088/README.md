---
nrhp_ref: '12000088'
nrhp_refs_all:
- '12000088'
name: Curran, Charles and Mary Louise, House
state: washington
county: Pierce
county_slug: pierce
city: University Place
address: 4009 Curran Ln.
gers_id: 7c2cfd6e-80ca-4bce-8d72-7486f144fbb0
status: finished
publishable: true
held_reason: null
lon: -122.5608882
lat: 47.2215985
eave_height_m: 3.9
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000088.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000088.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000088
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.7
  scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Photos not digitized. Fix: Inferred small
    house.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 12000088 — Curran, Charles and Mary Louise, House

4009 Curran Ln., University Place, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `7c2cfd6e-80ca-4bce-8d72-7486f144fbb0`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.5608882, 47.2215985].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 cached, photos not digitized; small house footprint 7.9x7.0m form inferred labelled.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Photos not digitized
5. Fix loop + re-judge — Inferred small house

## Gaps / inferred

- Photos not digitized; detail inferred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Photos not digitized. Fix: Inferred small house.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 3.5} (mean 2.7). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
