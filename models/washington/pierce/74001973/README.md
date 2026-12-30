---
nrhp_ref: '74001973'
nrhp_refs_all:
- '74001973'
name: Old City Hall
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 7th Ave. between Commerce and Pacific Ave.
gers_id: cfac1076-1df7-4a45-9cfd-a10d255190bb
status: finished
publishable: true
held_reason: null
lon: -122.4399715
lat: 47.2575149
eave_height_m: 15.4
total_height_m: 17.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001973.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001973.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001973
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.5
  scores:
    massing: 3.5
    openings: 3.5
    features: 4.0
    materials: 3.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Clock tower. Fix: Tower vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 74001973 — Old City Hall

7th Ave. between Commerce and Pacific Ave., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `cfac1076-1df7-4a45-9cfd-a10d255190bb`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4399715, 47.2575149].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Old City Hall brick block tall clock tower. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Clock tower
5. Fix loop + re-judge — Tower vs photo

## Gaps / inferred

- Clock faces omitted; footprint complex

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Clock tower. Fix: Tower vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 4.0, 'materials': 3.5, 'footprint': 3.0} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
