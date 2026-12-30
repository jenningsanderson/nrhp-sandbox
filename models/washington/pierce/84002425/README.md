---
nrhp_ref: '84002425'
nrhp_refs_all:
- '84002425'
name: Engine House No. 4
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 220-224 E. 26th St.
gers_id: f4beddce-d772-4f66-b389-fb001fb79101
status: finished
publishable: true
held_reason: null
lon: -122.4307972
lat: 47.238291
eave_height_m: 8.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002425.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002425.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002425
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.4
  scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Roof read/hose tower. Fix: Tower+bays vs
    photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 84002425 — Engine House No. 4

220-224 E. 26th St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `f4beddce-d772-4f66-b389-fb001fb79101`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4307972, 47.238291].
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
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Roof read/hose tower
5. Fix loop + re-judge — Tower+bays vs photo

## Gaps / inferred

- Apparatus doors as storefront glazing; signage omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Roof read/hose tower. Fix: Tower+bays vs photo.
Final scores: {'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
