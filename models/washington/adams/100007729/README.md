---
nrhp_ref: '100007729'
nrhp_refs_all:
- '100007729'
name: Bassett Hardware Co. Store
state: washington
county: Adams
county_slug: adams
city: Washtucna
address: 305 South Main St.
gers_id: a7df9007-5c4e-4871-bd7f-0011d647f7ef
status: finished
publishable: true
held_reason: null
lon: -118.3158272
lat: 46.7504648
eave_height_m: 6.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007729.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007729.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007729
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.6
  scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: No sources. Fix: Inferred store.'
sculpt: sculpt.py
index: models/washington/adams/index.yaml
---

# 100007729 — Bassett Hardware Co. Store

305 South Main St., Washtucna, Adams County, Washington.

Status **finished** (ship everything, quality noted). GERS `a7df9007-5c4e-4871-bd7f-0011d647f7ef`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-118.3158272, 46.7504648].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

NOT DIGITIZED. Brick hardware store form inferred from name/footprint labelled.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: No sources
5. Fix loop + re-judge — Inferred store

## Gaps / inferred

- No sources; inferred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: No sources. Fix: Inferred store.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 3.0} (mean 2.6). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
