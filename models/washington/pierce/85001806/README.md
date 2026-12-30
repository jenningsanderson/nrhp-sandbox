---
nrhp_ref: '85001806'
nrhp_refs_all:
- '85001806'
name: Rust, William Ross, House
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 1001 N. I St.
gers_id: 1b336a9f-4772-4e82-b4e1-08d56863a364
status: finished
publishable: true
held_reason: null
lon: -122.4632077
lat: 47.2663396
eave_height_m: 7.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001806.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001806.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001806
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.4
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Colonnade. Fix: Porch/dormers vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 85001806 — Rust, William Ross, House

1001 N. I St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `1b336a9f-4772-4e82-b4e1-08d56863a364`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4632077, 47.2663396].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Rust mansion classical 2-level colonnade porch dormers chimneys. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Colonnade
5. Fix loop + re-judge — Porch/dormers vs photo

## Gaps / inferred

- Footprint fill 0.67

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Colonnade. Fix: Porch/dormers vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
