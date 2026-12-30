---
nrhp_ref: '87001167'
nrhp_refs_all:
- '87001167'
name: Fox Island School
state: washington
county: Pierce
county_slug: pierce
city: Fox Island
address: Gway Dr. and Ninth St.
gers_id: 4049bc6e-bee9-4950-9a4b-e3844eee8e76
status: finished
publishable: true
held_reason: null
lon: -122.6214569
lat: 47.2540034
eave_height_m: 3.8
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001167.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001167.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001167
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.5
  scores:
    massing: 3.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 4.5
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Grouped windows. Fix: Entry gable vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 87001167 — Fox Island School

Gway Dr. and Ninth St., Fox Island, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `4049bc6e-bee9-4950-9a4b-e3844eee8e76`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.6214569, 47.2540034].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: low white school long grouped windows central entry gable. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Grouped windows
5. Fix loop + re-judge — Entry gable vs photo

## Gaps / inferred

- Grouped windows as bays

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Grouped windows. Fix: Entry gable vs photo.
Final scores: {'massing': 3.0, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 4.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
