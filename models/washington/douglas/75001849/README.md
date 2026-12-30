---
nrhp_ref: '75001849'
nrhp_refs_all:
- '75001849'
name: Douglas County Courthouse
state: washington
county: Douglas
county_slug: douglas
city: Waterville
address: Off U.S. 2
gers_id: a2abb754-9f35-4c36-a9ff-9983548d4b87
status: finished
publishable: true
held_reason: null
lon: -120.0678997
lat: 47.6460524
eave_height_m: 9.6
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001849.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001849.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001849
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.3
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 2.5
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: Merged annex footprint.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Tower spire/annex merge. Fix: Spire tower
    centred historic block.'
sculpt: sculpt.py
index: models/washington/douglas/index.yaml
---

# 75001849 — Douglas County Courthouse

Off U.S. 2, Waterville, Douglas County, Washington.

Status **finished** (ship everything, quality noted). GERS `a2abb754-9f35-4c36-a9ff-9983548d4b87`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.0678997, 47.6460524].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 2-story brick stone foundation daylight basement, bellcast hip roof, stepped parapet gable wings, square entrance tower Romanesque arch, tower shaft corbeling elliptical windows open balcony octagonal spire flagpole. Photo: tower/spire behind trees + annex.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Tower spire/annex merge
5. Fix loop + re-judge — Spire tower centred historic block

## Gaps / inferred

- Footprint merges annex; historic block centred fit down
- Bellcast/parapet wings simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Tower spire/annex merge. Fix: Spire tower centred historic block.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
