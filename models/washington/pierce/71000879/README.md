---
nrhp_ref: '71000879'
nrhp_refs_all:
- '71000879'
name: Meeker, Ezra, Mansion
state: washington
county: Pierce
county_slug: pierce
city: Puyallup
address: 321 Pioneer Ave., E.
gers_id: ab841cf3-d3b2-4548-99cd-3d65258d221d
status: finished
publishable: true
held_reason: null
lon: -122.2905871
lat: 47.1909612
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000879.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000879.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000879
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
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Mansion ornament. Fix: Porch/dormer vs
    photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 71000879 — Meeker, Ezra, Mansion

321 Pioneer Ave., E., Puyallup, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `ab841cf3-d3b2-4548-99cd-3d65258d221d`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.2905871, 47.1909612].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Italianate mansion 2-level porch arched windows bracketed eaves. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Mansion ornament
5. Fix loop + re-judge — Porch/dormer vs photo

## Gaps / inferred

- Ornament simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Mansion ornament. Fix: Porch/dormer vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
