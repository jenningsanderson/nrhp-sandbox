---
nrhp_ref: '91000630'
nrhp_refs_all:
- '91000630'
name: Olympic Club
state: washington
county: Island
county_slug: island
city: Langley
address: 230 1st St.
gers_id: 0b70b586-c397-430c-b119-9509899abab9
status: finished
publishable: true
held_reason: null
lon: -122.4091666
lat: 48.0410142
eave_height_m: 7.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000630.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000630.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000630
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.4
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.0
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: False front/canopy read. Fix: False front
    + canopy verified vs photo.'
sculpt: sculpt.py
index: models/washington/island/index.yaml
---

# 91000630 — Olympic Club

230 1st St., Langley, Island County, Washington.

Status **finished** (ship everything, quality noted). GERS `0b70b586-c397-430c-b119-9509899abab9`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4091666, 48.0410142].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 3-story wood commercial (2-story south facade, full story below rear slope), false front parapet boxed cornice above shallow gable, paired sash upper, two storefront bays recessed entry canopy, exterior stair porch side. Photo: dark false-front block, storefront, side stair.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: False front/canopy read
5. Fix loop + re-judge — False front + canopy verified vs photo

## Gaps / inferred

- Rear slope level/exterior stair simplified
- Signage omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: False front/canopy read. Fix: False front + canopy verified vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.0, 'footprint': 3.5} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
