---
nrhp_ref: '84003570'
nrhp_refs_all:
- '84003570'
name: Old Main
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: Park Ave., S. and Garfield St.
gers_id: 57484488-ee76-456e-a5ee-3590ab1f64a4
status: finished
publishable: true
held_reason: null
lon: -122.440467
lat: 47.1459748
eave_height_m: 13.8
total_height_m: 17.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003570.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003570.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003570
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.4
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Old Main scale. Fix: Dormers/bands vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 84003570 — Old Main

Park Ave., S. and Garfield St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `57484488-ee76-456e-a5ee-3590ab1f64a4`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.440467, 47.1459748].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Old Main large brick collegiate block steep roof dormers chimneys. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Old Main scale
5. Fix loop + re-judge — Dormers/bands vs photo

## Gaps / inferred

- Footprint complex

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Old Main scale. Fix: Dormers/bands vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
