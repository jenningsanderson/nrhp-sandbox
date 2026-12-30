---
nrhp_ref: 09000508
nrhp_refs_all:
- 09000508
name: Washington Building
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 1019 Pacific Ave.
gers_id: 49552723-5c67-48c5-b6c2-e76bbf225c92
status: finished
publishable: true
held_reason: null
lon: -122.4382477
lat: 47.2536482
eave_height_m: 54.0
total_height_m: 54.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000508.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000508.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000508
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.5
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Text-only tower. Fix: 17-story S7 plan.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 09000508 — Washington Building

1019 Pacific Ave., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `49552723-5c67-48c5-b6c2-e76bbf225c92`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4382477, 47.2536482].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 17-story Beaux Arts Washington Building 75x120ft granite base cream terra cotta penthouse. Photos not digitized.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Text-only tower
5. Fix loop + re-judge — 17-story S7 plan

## Gaps / inferred

- Text-only photos

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Text-only tower. Fix: 17-story S7 plan.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
