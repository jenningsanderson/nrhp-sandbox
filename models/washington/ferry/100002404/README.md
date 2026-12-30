---
nrhp_ref: '100002404'
nrhp_refs_all:
- '100002404'
name: Ferry County Courthouse
state: washington
county: Ferry
county_slug: ferry
city: Republic
address: 350 E Delaware Ave.
gers_id: a5d9e823-3785-4e9d-8cbb-6221f07b042a
status: finished
publishable: true
held_reason: null
lon: -118.7343001
lat: 48.6493544
eave_height_m: 10.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002404.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002404.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002404
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.4
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Text-only moderne detail. Fix: Bands/parapet/addition
    per S7.'
sculpt: sculpt.py
index: models/washington/ferry/index.yaml
---

# 100002404 — Ferry County Courthouse

350 E Delaware Ave., Republic, Ferry County, Washington.

Status **finished** (ship everything, quality noted). GERS `a5d9e823-3785-4e9d-8cbb-6221f07b042a`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-118.7343001, 48.6493544].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 text-only: PWA Art Moderne poured concrete 2-story raised basement, projecting entry pilasters transom, three window bands, recessed panels, winged-sun motifs, 1973 rear addition.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Text-only moderne detail
5. Fix loop + re-judge — Bands/parapet/addition per S7

## Gaps / inferred

- Photos not digitized; text-only
- Motifs/fluting simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Text-only moderne detail. Fix: Bands/parapet/addition per S7.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 3.5} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
