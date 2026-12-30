---
nrhp_ref: '06001214'
nrhp_refs_all:
- '06001214'
name: Balfour Dock Building
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 705 Dock St.
gers_id: 1d4169a1-00a1-493d-8c08-c413b4be3ede
status: finished
publishable: true
held_reason: null
lon: -122.4384862
lat: 47.259956
eave_height_m: 7.4
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001214.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001214.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001214
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.3
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Text-only wharf scale. Fix: S7 plan gable.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 06001214 — Balfour Dock Building

705 Dock St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `1d4169a1-00a1-493d-8c08-c413b4be3ede`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4384862, 47.259956].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: single-story timber wharf warehouse 143x300ft, horizontal wood siding, brick firewall north end, asphalt gable clerestory band, multi-pane bay windows, broad eaves brackets. Photos not digitized.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Text-only wharf scale
5. Fix loop + re-judge — S7 plan gable

## Gaps / inferred

- Text-only photos; footprint site larger, S7 plan centred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Text-only wharf scale. Fix: S7 plan gable.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 3.0} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
