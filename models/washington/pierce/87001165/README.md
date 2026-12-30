---
nrhp_ref: '87001165'
nrhp_refs_all:
- '87001165'
name: Anderson Island School
state: washington
county: Pierce
county_slug: pierce
city: Anderson Island
address: Eckenstam-Johnson Rd.
gers_id: 41957998-ebc1-4bdb-abf3-035b6651ae10
status: finished
publishable: true
held_reason: null
lon: -122.7049052
lat: 47.1588347
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001165.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001165.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001165
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.5
  scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 4.0
  held_reason: null
  iterations: 5
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Elongated footprint read. Fix: Hip porch/chimney
    verified.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 87001165 — Anderson Island School

Eckenstam-Johnson Rd., Anderson Island, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `41957998-ebc1-4bdb-abf3-035b6651ae10`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7049052, 47.1588347].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: wood hip-roof one-room school weatherboard, truncated hip cedar shingles exposed rafters, brick chimney SW, grouped sash north/west, east full-width hip porch turned posts two doors. Photo matches.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Elongated footprint read
5. Fix loop + re-judge — Hip porch/chimney verified

## Gaps / inferred

- Grouped windows as bays

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Elongated footprint read. Fix: Hip porch/chimney verified.
Final scores: {'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
