---
nrhp_ref: '93000357'
nrhp_refs_all:
- '93000357'
name: Masonic Temple Building--Temple Theater
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 47 St. Helens Ave.
gers_id: f35e719d-9abe-40dc-a02f-a207eff4e567
status: finished
publishable: true
held_reason: null
lon: -122.4456556
lat: 47.2626317
eave_height_m: 16.5
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000357.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000357.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000357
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
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Interior photo only. Fix: Inferred masonry
    block.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 93000357 — Masonic Temple Building--Temple Theater

47 St. Helens Ave., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `f35e719d-9abe-40dc-a02f-a207eff4e567`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4456556, 47.2626317].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 cached; photo interior only. Masonic Temple/theatre large masonry block inferred from name/footprint labelled.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Interior photo only
5. Fix loop + re-judge — Inferred masonry block

## Gaps / inferred

- Exterior photo not in set; form inferred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Interior photo only. Fix: Inferred masonry block.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 2.5} (mean 2.5). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
