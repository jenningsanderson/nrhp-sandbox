---
nrhp_ref: '91000642'
nrhp_refs_all:
- '91000642'
name: US Post Office--Clarkston Main
state: washington
county: Asotin
county_slug: asotin
city: Clarkston
address: 949 6th St.
gers_id: 65db8442-c717-480b-a478-0cdf67ef2fa6
status: finished
publishable: true
held_reason: null
lon: -117.0452803
lat: 46.4111104
eave_height_m: 5.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000642.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000642.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000642
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.8
  scores:
    massing: 3.5
    openings: 4.0
    features: 3.5
    materials: 3.5
    footprint: 4.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Hip roof too tall/pyramidal on square plan
    vs photo. Fix: Ridge lowered 7.6->7.0m, cupola retained.'
sculpt: sculpt.py
index: models/washington/asotin/index.yaml
---

# 91000642 — US Post Office--Clarkston Main

949 6th St., Clarkston, Asotin County, Washington.

Status **finished** (ship everything, quality noted). GERS `65db8442-c717-480b-a478-0cdf67ef2fa6`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-117.0452803, 46.4111104].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: one-story buff brick, raised basement, five-bay front, eagle grille entry, limestone frieze/cornice, tile hip front/flat rear, square copper cupola, tall windows. Photo viewed.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Hip roof too tall/pyramidal on square plan vs photo
5. Fix loop + re-judge — Ridge lowered 7.6->7.0m, cupola retained

## Gaps / inferred

- Rear flat roof as hip continuation; eagle omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Hip roof too tall/pyramidal on square plan vs photo. Fix: Ridge lowered 7.6->7.0m, cupola retained.
Final scores: {'massing': 3.5, 'openings': 4.0, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5} (mean 3.8). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
