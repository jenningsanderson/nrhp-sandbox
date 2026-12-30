---
nrhp_ref: '82004277'
nrhp_refs_all:
- '82004277'
name: Boatman-Ainsworth Hose
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 6000 12th St., SW
gers_id: 001df56b-2104-42e1-8586-b9d64ce86209
status: finished
publishable: true
held_reason: null
lon: -122.5169112
lat: 47.1553832
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004277.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004277.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004277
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
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Rear wing. Fix: Entry porch+wing vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 82004277 — Boatman-Ainsworth Hose

6000 12th St., SW, Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `001df56b-2104-42e1-8586-b9d64ce86209`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.5169112, 47.1553832].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 1.5-story plank house medium gable E-W symmetrical north facade, centre door transom hip entry porch, rear kitchen wing saltbox dormers, white dark shutters wood shingles. Photo matches.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Rear wing
5. Fix loop + re-judge — Entry porch+wing vs photo

## Gaps / inferred

- Shutters omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Rear wing. Fix: Entry porch+wing vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
