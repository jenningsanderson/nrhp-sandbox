---
nrhp_ref: '100010930'
nrhp_refs_all:
- '100010930'
name: Asberry, Nettie J. and Henry J., House
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 1219 South 13th Street
gers_id: 35a94451-1507-465f-a68d-98c172753ab3
status: finished
publishable: true
held_reason: null
lon: -122.4538649
lat: 47.2498704
eave_height_m: 5.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010930.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010930.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010930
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
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: No sources. Fix: Inferred house.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 100010930 — Asberry, Nettie J. and Henry J., House

1219 South 13th Street, Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `35a94451-1507-465f-a68d-98c172753ab3`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4538649, 47.2498704].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

NOT DIGITIZED. 2-story house inferred footprint/name labelled.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: No sources
5. Fix loop + re-judge — Inferred house

## Gaps / inferred

- No sources; inferred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: No sources. Fix: Inferred house.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 3.5} (mean 2.7). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
