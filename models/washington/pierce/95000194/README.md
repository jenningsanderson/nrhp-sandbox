---
nrhp_ref: '95000194'
nrhp_refs_all:
- '95000194'
name: Smith, Peter, Farm--Donation Land Claim
state: washington
county: Pierce
county_slug: pierce
city: Parkland
address: 12504 Spanaway Loop Rd.
gers_id: 950c4f7c-4716-4028-8deb-39249d24ac06
status: finished
publishable: true
held_reason: null
lon: -122.4613973
lat: 47.1451598
eave_height_m: 5.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000194.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000194.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000194
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.7
  scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: House not in photo. Fix: Inferred farmhouse.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 95000194 — Smith, Peter, Farm--Donation Land Claim

12504 Spanaway Loop Rd., Parkland, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `950c4f7c-4716-4028-8deb-39249d24ac06`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4613973, 47.1451598].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 cached; photo farm field/tree only. Farmhouse form inferred labelled.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: House not in photo
5. Fix loop + re-judge — Inferred farmhouse

## Gaps / inferred

- House not in photo

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: House not in photo. Fix: Inferred farmhouse.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 3.5} (mean 2.7). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
