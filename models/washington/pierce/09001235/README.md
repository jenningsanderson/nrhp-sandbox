---
nrhp_ref: 09001235
nrhp_refs_all:
- 09001235
name: Blue Mouse Theatre
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 2611 N. Proctor St.
gers_id: 193f80bd-9bf0-427a-ad87-d475718dd9b8
status: finished
publishable: true
held_reason: null
lon: -122.4885311
lat: 47.2716285
eave_height_m: 7.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09001235.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09001235.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09001235
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.5
  scores:
    massing: 3.5
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 4.5
  held_reason: null
  iterations: 5
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Text-only theatre. Fix: Hip lobby/auditorium.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 09001235 — Blue Mouse Theatre

2611 N. Proctor St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `193f80bd-9bf0-427a-ad87-d475718dd9b8`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4885311, 47.2716285].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: brick theatre hip/flat auditorium, bracketed hip 2-story lobby front, red brick stucco half-timber accent, concrete foundation. Photos not digitized.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Text-only theatre
5. Fix loop + re-judge — Hip lobby/auditorium

## Gaps / inferred

- Text-only photos; marquee omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Text-only theatre. Fix: Hip lobby/auditorium.
Final scores: {'massing': 3.5, 'openings': 3.0, 'features': 3.0, 'materials': 3.5, 'footprint': 4.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
