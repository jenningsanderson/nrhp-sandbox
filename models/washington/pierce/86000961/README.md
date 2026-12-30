---
nrhp_ref: '86000961'
nrhp_refs_all:
- '86000961'
name: Fire Station No. 15
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 3510 E. Eleventh St.
gers_id: a01a9a31-79b4-43fa-a0c6-8ce7a0101a14
status: finished
publishable: true
held_reason: null
lon: -122.396766
lat: 47.275438
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000961.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000961.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000961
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
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Arched bays/tower. Fix: Tower+arches vs
    photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 86000961 — Fire Station No. 15

3510 E. Eleventh St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `a01a9a31-79b4-43fa-a0c6-8ce7a0101a14`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.396766, 47.275438].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo+S7 cached: fire station apparatus bays, form/materials from photo.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Arched bays/tower
5. Fix loop + re-judge — Tower+arches vs photo

## Gaps / inferred

- Apparatus doors as storefront glazing; signage omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Arched bays/tower. Fix: Tower+arches vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
