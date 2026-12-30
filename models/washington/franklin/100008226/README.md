---
nrhp_ref: '100008226'
nrhp_refs_all:
- '100008226'
name: Morningstar Baptist Church
state: washington
county: Franklin
county_slug: franklin
city: Pasco
address: 631 South Douglas Ave.
gers_id: 29d4d7b2-1328-4e42-bdab-b23df53a2846
status: finished
publishable: true
held_reason: null
lon: -119.0718246
lat: 46.2281931
eave_height_m: 5.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008226.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008226.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008226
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
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: No digitized sources. Fix: None possible;
    labelled inference shipped.'
sculpt: sculpt.py
index: models/washington/franklin/index.yaml
---

# 100008226 — Morningstar Baptist Church

631 South Douglas Ave., Pasco, Franklin County, Washington.

Status **finished** (ship everything, quality noted). GERS `29d4d7b2-1328-4e42-bdab-b23df53a2846`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.0718246, 46.2281931].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

NOT DIGITIZED: Text/Photos PDFs unavailable (.missing). Footprint-rooted church form from name/type only, labelled inference, not photo-reviewed.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: No digitized sources
5. Fix loop + re-judge — None possible; labelled inference shipped

## Gaps / inferred

- No sources digitized; form inferred
- Queued re-sculpt when sources available

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: No digitized sources. Fix: None possible; labelled inference shipped.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 3.5} (mean 2.7). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
