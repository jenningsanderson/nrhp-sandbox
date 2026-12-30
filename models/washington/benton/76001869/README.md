---
nrhp_ref: '76001869'
nrhp_refs_all:
- '76001869'
name: Benton County Courthouse
state: washington
county: Benton
county_slug: benton
city: Prosser
address: Dudley Ave. and Market St.
gers_id: 071cb8fc-8b1b-4438-96e4-04af7ec7686d
status: finished
publishable: true
held_reason: null
lon: -119.7706034
lat: 46.2034821
eave_height_m: 12.8
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001869.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001869.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001869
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
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Portico/pediment. Fix: Columns+entablature
    verified.'
sculpt: sculpt.py
index: models/washington/benton/index.yaml
---

# 76001869 — Benton County Courthouse

Dudley Ave. and Market St., Prosser, Benton County, Washington.

Status **finished** (ship everything, quality noted). GERS `071cb8fc-8b1b-4438-96e4-04af7ec7686d`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.7706034, 46.2034821].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: reinforced concrete striated brick, white terra cotta classical, 90x70ft rectangle, 7 bays north, daylight basement belt course, brick parapet flat roof, central portico Ionic columns balcony. Photo: brick courthouse portico pediment.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Portico/pediment
5. Fix loop + re-judge — Columns+entablature verified

## Gaps / inferred

- Pediment/terra cotta simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Portico/pediment. Fix: Columns+entablature verified.
Final scores: {'massing': 3.5, 'openings': 4.0, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5} (mean 3.8). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
