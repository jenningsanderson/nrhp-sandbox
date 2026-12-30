---
nrhp_ref: '11000279'
nrhp_refs_all:
- '11000279'
name: Slagle, Jesse W. & Elizabeth, House
state: washington
county: Ferry
county_slug: ferry
city: Republic
address: 912 S. Keller St.
gers_id: fcb63cf8-e14a-4895-b979-4b0024207db9
status: finished
publishable: true
held_reason: null
lon: -118.7361025
lat: 48.6447071
eave_height_m: 3.9
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000279.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000279.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000279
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
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Text-only cross gable. Fix: Ell+porch+chimneys
    per S7.'
sculpt: sculpt.py
index: models/washington/ferry/index.yaml
---

# 11000279 — Slagle, Jesse W. & Elizabeth, House

912 S. Keller St., Republic, Ferry County, Washington.

Status **finished** (ship everything, quality noted). GERS `fcb63cf8-e14a-4895-b979-4b0024207db9`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-118.7361025, 48.6447071].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 text-only: 1-story Queen Anne cross-gable drop siding post/pier, two brick chimneys, west front ell entry porch hip roof, cutaway bay, screened rear porch, metal roof.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Text-only cross gable
5. Fix loop + re-judge — Ell+porch+chimneys per S7

## Gaps / inferred

- Photos not digitized; text-only
- Bay/screen porch simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Text-only cross gable. Fix: Ell+porch+chimneys per S7.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 3.5} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
