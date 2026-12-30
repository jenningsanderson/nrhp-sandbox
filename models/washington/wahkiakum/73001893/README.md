---
nrhp_ref: '73001893'
nrhp_refs_all:
- '73001893'
name: Pioneer Church
state: washington
county: Wahkiakum
county_slug: wahkiakum
city: Cathlamet
address: Alley St.
gers_id: 854a2d38-3578-4500-a762-47223388695b
status: finished
publishable: true
held_reason: null
lon: -123.3837087
lat: 46.2013982
eave_height_m: 5.0
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001893.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001893.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001893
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
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Tower/porch read. Fix: Spire tower + peaked
    porch verified vs photo.'
sculpt: sculpt.py
index: models/washington/wahkiakum/index.yaml
---

# 73001893 — Pioneer Church

Alley St., Cathlamet, Wahkiakum County, Washington.

Status **finished** (ship everything, quality noted). GERS `854a2d38-3578-4500-a762-47223388695b`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-123.3837087, 46.2013982].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: shingled roof full of pitches/angles, tower fish-scale shingles louvered+stained glass, large stained windows, nave stairs+peaked porch, basement door street level. Photo: white church steep spire, pointed windows, entry porch.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Tower/porch read
5. Fix loop + re-judge — Spire tower + peaked porch verified vs photo

## Gaps / inferred

- Stained glass plain accent; basement slope simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Tower/porch read. Fix: Spire tower + peaked porch verified vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
