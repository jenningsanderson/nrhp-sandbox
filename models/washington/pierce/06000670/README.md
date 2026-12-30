---
nrhp_ref: '06000670'
nrhp_refs_all:
- '06000670'
name: Rhodes, Henry A. and Birdella, House
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 701 North J St.
gers_id: 0148cb9a-9115-472b-be9e-1c18eda85c97
status: finished
publishable: true
held_reason: null
lon: -122.4593211
lat: 47.2640002
eave_height_m: 6.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000670.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000670.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000670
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
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: House detail. Fix: Hip/dormer vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 06000670 — Rhodes, Henry A. and Birdella, House

701 North J St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `0148cb9a-9115-472b-be9e-1c18eda85c97`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4593211, 47.2640002].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: hip-roof house dormer bay windows porch. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: House detail
5. Fix loop + re-judge — Hip/dormer vs photo

## Gaps / inferred

- Footprint fill 0.53

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: House detail. Fix: Hip/dormer vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
