---
nrhp_ref: '95000222'
nrhp_refs_all:
- '95000222'
name: Building at 1602 South G Street
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 1602 S. G St.
gers_id: 328f3b37-4117-4120-b95f-9ec6bae8b992
status: finished
publishable: true
held_reason: null
lon: -122.4450075
lat: 47.24722
eave_height_m: 6.6
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000222.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000222.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000222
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
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Box bays. Fix: Bays+storefront.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 95000222 — Building at 1602 South G Street

1602 S. G St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `328f3b37-4117-4120-b95f-9ec6bae8b992`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4450075, 47.24722].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 2-story wood Stick corner store+apartments, storefront large panes, overhanging box bays bracketed pent roof weatherboard. Photo matches.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Box bays
5. Fix loop + re-judge — Bays+storefront

## Gaps / inferred

- Pent roof/brackets simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Box bays. Fix: Bays+storefront.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
