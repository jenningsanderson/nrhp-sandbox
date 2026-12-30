---
nrhp_ref: '11000627'
nrhp_refs_all:
- '11000627'
name: Skansie, Andrew & Bertha, Net Shed and House
state: washington
county: Pierce
county_slug: pierce
city: Gig Harbor
address: 3207 Harborview Dr.
gers_id: f89e92ae-10d8-4119-8756-dfa378054f48
status: finished
publishable: true
held_reason: null
lon: -122.5826182
lat: 47.3321171
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000627.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000627.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000627
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.4
  scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint: 2.0
  held_reason: null
  iterations: 5
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Photos not digitized. Fix: Inferred shed/house.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 11000627 — Skansie, Andrew & Bertha, Net Shed and House

3207 Harborview Dr., Gig Harbor, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `f89e92ae-10d8-4119-8756-dfa378054f48`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.5826182, 47.3321171].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 cached, photos not digitized; net shed + house form inferred labelled.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Photos not digitized
5. Fix loop + re-judge — Inferred shed/house

## Gaps / inferred

- Photos not digitized; footprint fill 0.42

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Photos not digitized. Fix: Inferred shed/house.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 2.0} (mean 2.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
