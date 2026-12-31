---
nrhp_ref: '83000171'
name: Greene, Richard Wickes, House
state: rhode-island
county: Kent
city: Warwick
address: 27 Homestead Ave.
gers_id: ae1f72d7-be1d-4ccc-9813-138988854cab
overture_version: 4
status: finished
lon: -71.37988283
lat: 41.68112183
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000171.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000171.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000171
sculpt: sculpt.py
anchor:
  lon: -71.37988283
  lat: 41.68112183
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d06053e751d851c0c45be7df2ed74440b81e85eb51d851c07235b22b2dd744406d37c1374dd851c001c287122dd744409dbb5d2f4dd851c0db4fc6f830d74440ada415df50d851c07c478d0931d744407d2079e750d851c0c45be7df2ed74440d06053e751d851c0c45be7df2ed74440
  bbox:
  - -71.38
  - 41.681063
  - -71.379711
  - 41.681184
publishable: true
held_reason: null
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: bdab2d94-38d9-4f62-887f-80dd0d493d46
  judge_agent: d5fbd23d-7d12-4889-9d9d-e1f3816f759c
  fix_agent: b2bbecf1-516b-44dd-af04-f8d7928de7fe
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: one-of-several
---

# 83000171 — Greene, Richard Wickes, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting
independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1849, very large 2.5-story gable-roofed clapboard Federal/Greek Revival transitional, square plan with rear ell (now 2-car garage, ell chimney gone, was Five Chimneys), fieldstone foundation, Greek Revival doorway paneled pilasters/entablature centre of five-bay east facade, center-hall plan, four brick end chimneys (NW replaced outside wall). Photo ph-1 facing NW: east facade 5 bays, south gable side receding, end chimneys, dark roof.

## Match decision

Chosen ae1f72d7 score 90.0 point-in-footprint dist 0.0m area 273.2m2; outline = square main block east + west ell/garage south half, converging with square-plan + rear ell text. Margin over 331b284b (2.3, 37.7m). Identity confident; footprint merged main+ell.
Chosen GERS ae1f72d7-be1d-4ccc-9813-138988854cab (Overture version 4, score 90.0,
dist 0.0m, area 273.2m2). Anchor = footprint ring vertex-mean
(-71.37988283, 41.68112183), never the NRHP point (-71.37986475399998, 41.681068362000076).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 10.2m from very large 2.5 stories + photo; no Overture height.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. No Mapillary
used (NPS photos sufficient).

## Stage 5 (judge fix, 2026-12-30)

Addressing JUDGE.md HELD 3.00: invented NW hip-roofed block removed,
leaving footprint notch open over south-half west ell/garage; four
chimneys slimmed (w 0.7, top 10.9) inside gable ends, NW replacement
stack modelled full-height outside west wall; north-side ground windows
added; whiter clapboard with baseColorFactor written; muted brick accent,
fieldstone (grey) foundation instead of red band; dark sash. Regression
check vs stage-3: five-bay east facade regular, chimney count/type
preserved at reduced prominence. Saved `rounds/stage-5.gltf`
(= candidate), rendered `render.png`, verified `uv run python sculpt.py`
exit 0. Not implemented: ell/garage interior detail. Awaiting independent
re-judge; no new score claimed.

## Judge reviews

# Judge review — 83000171 Greene, Richard Wickes, House

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + photos in cache-kent-5, README/sculpt.py, and
`judge-render.png` rendered from `candidate.gltf` (= rounds/stage-3)
with `pipeline/render_gltf_png.py`. Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit.

Final scores: 3/3.5/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Invented hip-roofed NW block fills the footprint notch, and four chimneys are oversized red slabs through the eaves
footprintProblem: partial

## Per-category justification
- Massing/roof 3: Very large square main 14.3x13.4 eave6.8/ridge10.2 + west ell/garage; extra hip block -4.5..0/0.6..6.8 has no evidence, ell roof junction clunky.
- Openings/bays 3.5: Five-bay east facade, side bays, central door regular; ell/garage openings sparse, north side upper-only.
- Features 3: Greek Revival entablature/pilasters, steps, four end chimneys present; chimneys 0.95w to11.2 oversized, NW exterior replacement not distinguished.
- Materials/color 3: Clapboard, dark roof; walls beige not white, foundation/chimneys saturated red band/slabs vs brick/fieldstone.
- Footprint fit 2.5: Point-in score90 identity confident, but model fills merged footprint notch with hip block and ell/garage extent overstates plan.

## Identity assessment
Confident identity; footprint merged main+ell/garage, problem is plan overfill not wrong building.

## Regression/detail check
Windows regular; chimneys correct count/silhouette type but scale regression in prominence; no spire confusion.

## Concrete fix instructions
1. Remove/replace NW hip block to match footprint notch/ell, slim chimneys inside gable ends, fieldstone foundation, whiter walls.

Retry verification (2026-12-30): prior JUDGE.md found complete (not partial); independent re-check of README/sculpt.py, cache-kent-5 photo ph-1, and regenerated `judge-render.png` from current `candidate.gltf` confirms scores/verdict above unchanged.

## Re-judge (stage-5, 2026-12-30, independent)

Re-judged stage-5 `candidate.gltf` (= `rounds/stage-5.gltf`, verified identical)
against prior JUDGE/README/sculpt.py, cache-kent-5 nomination text/photos, and
regenerated `judge-render.png` via `pipeline/render_gltf_png.py`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Four chimneys, though slimmed, still read as tall red slabs; west ell/garage walls are largely blank
footprintProblem: partial

Per-category: Massing/roof 3.5: square main plus south-half west ell/garage, NW notch now open. Openings/bays 3.5: five-bay east facade, side rows incl. north ground floor, garage door; ell sparse. Features 3.5: Greek Revival pilasters/entablature, steps, four end chimneys incl. NW exterior replacement. Materials/color 3.5: white clapboard, muted brick, grey fieldstone band. Footprint fit 3.5: confident point-in merged footprint, invented NW hip block removed so plan no longer overfilled.
Regression check: Windows regular, chimney count/type preserved at reduced prominence; no regression vs stage-3.
