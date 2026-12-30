---
nrhp_ref: '95000225'
nrhp_refs_all:
- '95000225'
name: House at 2326 South L Street
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 2326 S. L St.
gers_id: 989fcf53-98f9-4e49-babf-233a77389309
status: finished
publishable: true
held_reason: null
lon: -122.4504587
lat: 47.2384946
eave_height_m: 6.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000225.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000225.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000225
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
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: House detail. Fix: Front gable porch vs
    photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 95000225 — House at 2326 South L Street

2326 S. L St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `989fcf53-98f9-4e49-babf-233a77389309`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4504587, 47.2384946].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo+S7 cached house form.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: House detail
5. Fix loop + re-judge — Front gable porch vs photo

## Gaps / inferred

- Ornament simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: House detail. Fix: Front gable porch vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
