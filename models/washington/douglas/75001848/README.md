---
nrhp_ref: '75001848'
nrhp_refs_all:
- '75001848'
name: Gallaher House
state: washington
county: Douglas
county_slug: douglas
city: Mansfield
address: 600 12th St.
gers_id: ce8119bc-9e12-4134-81ce-5a1c993eaff5
status: finished
publishable: true
held_reason: null
lon: -119.6769562
lat: 48.0075647
eave_height_m: 4.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001848.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001848.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001848
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.3
  scores:
    massing: 3.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Octagon/dormers. Fix: Pyramid roof+porch+dormers
    read.'
sculpt: sculpt.py
index: models/washington/douglas/index.yaml
---

# 75001848 — Gallaher House

600 12th St., Mansfield, Douglas County, Washington.

Status **finished** (ship everything, quality noted). GERS `ce8119bc-9e12-4134-81ce-5a1c993eaff5`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.6769562, 48.0075647].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: octagonal frame house fieldstone foundation, steep 8-sided pyramid shingle roof, large gable dormer each facet + smaller above (16 dormers), front porch under roof Doric columns, bay windows entry. Photo: octagon house dormered pyramid roof porch.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Octagon/dormers
5. Fix loop + re-judge — Pyramid roof+porch+dormers read

## Gaps / inferred

- Octagon read as square+hip; dormers 3 of 16 shown front
- Cresting/finials omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Octagon/dormers. Fix: Pyramid roof+porch+dormers read.
Final scores: {'massing': 3.0, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 3.5} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
