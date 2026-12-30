---
nrhp_ref: '14001108'
nrhp_refs_all:
- '14001108'
name: Cushman Substation
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 3713 N. 19th St.
gers_id: 28985b79-a1c7-453f-939d-4b5c2d179da7
status: finished
publishable: true
held_reason: null
lon: -122.4867486
lat: 47.2666763
eave_height_m: 11.4
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001108.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001108.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001108
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.7
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 4.5
  held_reason: null
  iterations: 5
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Text-only substation. Fix: 7x4 bays parapet.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 14001108 — Cushman Substation

3713 N. 19th St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `28985b79-a1c7-453f-939d-4b5c2d179da7`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4867486, 47.2666763].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: board-formed concrete Classical substation 3 stories+basement 7x4 bays shallow gable behind parapet, entablature pilasters, metal sash 24-light banks, temple entry south. Photos not digitized.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Text-only substation
5. Fix loop + re-judge — 7x4 bays parapet

## Gaps / inferred

- Text-only photos; transmission towers out of scope

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Text-only substation. Fix: 7x4 bays parapet.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5} (mean 3.7). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
