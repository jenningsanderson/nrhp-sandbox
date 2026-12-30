---
nrhp_ref: '95000220'
nrhp_refs_all:
- '95000220'
name: House at 2314 South Ainsworth Avenue
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 2314 S. Ainsworth Ave.
gers_id: fe8d595e-cf44-4b30-89ce-ba3492a2568f
status: finished
publishable: true
held_reason: null
lon: -122.4562865
lat: 47.2383157
eave_height_m: 3.9
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000220.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000220.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000220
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
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Craftsman detail. Fix: Dormer/porch vs
    photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 95000220 — House at 2314 South Ainsworth Avenue

2314 S. Ainsworth Ave., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `fe8d595e-cf44-4b30-89ce-ba3492a2568f`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4562865, 47.2383157].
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
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Craftsman detail
5. Fix loop + re-judge — Dormer/porch vs photo

## Gaps / inferred

- Ornament simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Craftsman detail. Fix: Dormer/porch vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
