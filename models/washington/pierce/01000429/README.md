---
nrhp_ref: 01000429
nrhp_refs_all:
- 01000429
name: Nisqually Power Substation
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 2416 S. C St.
gers_id: 51e68213-e7f4-4b5c-8d75-7079d71cc6df
status: finished
publishable: true
held_reason: null
lon: -122.4371992
lat: 47.2391304
eave_height_m: 9.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000429.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000429.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000429
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.2
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 2.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Substation complex. Fix: Bands/base vs
    photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 01000429 — Nisqually Power Substation

2416 S. C St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `51e68213-e7f4-4b5c-8d75-7079d71cc6df`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4371992, 47.2391304].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: brick substation 2 stories stone base large industrial sash flat roof cornice. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Substation complex
5. Fix loop + re-judge — Bands/base vs photo

## Gaps / inferred

- Footprint complex

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Substation complex. Fix: Bands/base vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 2.5} (mean 3.2). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
