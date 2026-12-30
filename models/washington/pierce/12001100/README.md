---
nrhp_ref: '12001100'
nrhp_refs_all:
- '12001100'
name: Whitman Elementary School
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 1120 S. 39th St.
gers_id: f712d02e-c18c-45cd-8560-4c1d1ba1044c
status: finished
publishable: true
held_reason: null
lon: -122.4363823
lat: 47.2128994
eave_height_m: 7.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12001100.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12001100.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12001100
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.5
  scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint: 2.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Photos not digitized school. Fix: Inferred.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 12001100 — Whitman Elementary School

1120 S. 39th St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `f712d02e-c18c-45cd-8560-4c1d1ba1044c`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4363823, 47.2128994].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 cached, photos not digitized; elementary school brick form inferred labelled (footprint partial).

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Photos not digitized school
5. Fix loop + re-judge — Inferred

## Gaps / inferred

- Photos not digitized; footprint 92m2 partial

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Photos not digitized school. Fix: Inferred.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 2.5} (mean 2.5). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
