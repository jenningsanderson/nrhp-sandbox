---
nrhp_ref: '75001866'
nrhp_refs_all:
- '75001866'
name: Engine House No. 9
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 611 N. Pine St.
gers_id: cc4b39f0-cfc4-439f-a453-4b194aaea230
status: finished
publishable: true
held_reason: null
lon: -122.4733469
lat: 47.2559132
eave_height_m: 7.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001866.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001866.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001866
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.4
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Stone engine house. Fix: Hip stone vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 75001866 — Engine House No. 9

611 N. Pine St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `cc4b39f0-cfc4-439f-a453-4b194aaea230`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4733469, 47.2559132].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo+S7 cached: fire station apparatus bays, form/materials from photo.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Stone engine house
5. Fix loop + re-judge — Hip stone vs photo

## Gaps / inferred

- Apparatus doors as storefront glazing; signage omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Stone engine house. Fix: Hip stone vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 3.5} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
