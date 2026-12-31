---
nrhp_ref: '71000225'
name: Robinson House
state: delaware
county: new_castle
city: Claymont
address: Naaman's Corner
gers_id: 04f6f934-f0d8-428b-994c-bb9e4b3833ca
overture_version: 2
status: held
lon: -75.4418161
lat: 39.8102757
eave_height_m: 6.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000225.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000225.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000225
anchor:
  lon: -75.4418161
  lat: 39.8102757
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000071e2ab1d45dc52c0379fdf9cb6e743408f54dff945dc52c0a8ca5246b7e743400615b07845dc52c007cd53c2b8e743402827da5548dc52c0b80f2f3ebbe74340a57098c349dc52c0f090bd39b7e74340b8fe02e646dc52c03e4ee2bdb4e7434029d1ed8046dc52c0eabf18dbb5e7434095fda9a745dc52c0a3135333b5e7434071e2ab1d45dc52c0379fdf9cb6e74340
  bbox:
  - -75.4420022
  - 39.8102033
  - -75.4417185
  - 39.8104017
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000225 — Robinson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement); stage-3 = candidate. After render
check, plinth slabs were trimmed to footprint blocks (and, for the Court
House, floating cupola-window segments removed), then all stages were
re-saved so stage-3 still equals candidate. Status held, pending judge.
No Mapillary used; NPS nomination photos sufficient.

## Evidence

"two-and-one-half stories"; eastern stone / western frame painted white; Doric portico front; small square two-storey blockhouse (Sec.7, paraphrased in sculpt docstring; Photos front-from-south, portico, blockhouse-from-southeast, back-north dormers viewed)

## Match decision

Top candidate accepted: GERS 04f6f934-f0d8-428b-994c-bb9e4b3833ca v2, score 54.1,
dist 10.9 m, area 296.8 m2, Overture name "Robinson House",
evidence ['dist 10.9m', "name-sim 1.00 'Robinson House'"]. Identity confidence: confident.
NRHP point [-75.44186846699995, 39.81011013500006] is never the anchor; anchor is the footprint ring
vertex-mean (-75.4418161, 39.8102757), unverified.
Footprint problem: merged complex (main + blockhouse + connector/dependency in one footprint).

## Model / stages / heights

1. Massing: Main gabled block with south Doric portico over frame portion, dormers both slopes, SE square blockhouse with pyramid roof, low enclosed connector.
2. Openings/features: doors/windows/bays per Section 7 and photos above.
3. Materials/refinement: palette/texture, trim bands, columns/chimneys/
   dormers/balustrades as documented in `sculpt.py`.

Eave 6.2 m, total 9.8 m (see height note in `sculpt.py`).

## Uncertainties

Main depth 13m in footprint likely merges rear dependency; east/west stone-frame split at u=4 inferred; rear openings follow bay rhythm.

## Stage 5 fix (2026-12-31)
Judge largest discrepancy: main block ~13 m deep with oversized gable swallowing rear dependency, dwarfing portico/blockhouse. Fix: main house cut to front 8.3 m (v-5.5..2.8), ridge 9.4->8.7 m; rear strip remodelled as the separate one-storey stone dependency of Sec.7 (eave 3.3 m, low gable to 4.2 m, recessed ends, regular one-storey rear bays, main rear upper windows above its roof); north dormers/chimneys/band moved onto the shallower main block; portico given deck and five Doric columns per photo; blockhouse loophole windows under eaves added. Regression: bay rhythm preserved, no new complexity without text/photo evidence, footprint/GERS/anchor unchanged. Render checked vs nomination photos: dependency now reads as low separate volume, blockhouse and portico no longer dwarfed. `rounds/stage-5.gltf` byte-identical to candidate.

## Judge reviews

# Judge — 71000225 (NJ8, separate critical judge, did not sculpt)

Final scores: 2.5/3.0/3.0/4.0/2.5 = 3.0
Verdict: HELD
Largest discrepancy: Main block modelled ~13 m deep with an oversized gable roof, swallowing the rear dependency and dwarfing the portico/blockhouse.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps), against cached NPS nomination text/photos in cache-NC5 and a fresh render of candidate.gltf (judge-scratch-NJ8/71000225.png).

Identity confidence: confident (exact Overture name Robinson House, 10.9 m). Massing/roof 2.5: two-storey gabled main house, SE square blockhouse with pyramid roof and connector are present, but render shows main depth/roof far too bulky for the white stone/frame house in photos, and blockhouse reads as blank annex. Openings/bays 3.0: regular front/rear bays and dormers both slopes coded, but dormer fronts are blank boxes and several elevations are near-blank in render. Features 3.0: Doric portico columns, chimneys, dormers present; portico is recessed/hidden and east-stone/west-frame split not legible. Materials/color 4.0: painted-white stucco walls and dark roof match text/photos. Footprint fit 2.5: merged complex (main+blockhouse+connector/rear dependency in one footprint); depth likely merges dependency. Below pass bar (mean<3.5, categories<3).

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.0/3.5/4.0/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Main gable/dormer mass still dominates the render and dormer fronts/blockhouse walls read largely blank, though the rear dependency is now a separate low volume.
footprintProblem: merged
Justification: candidate.gltf byte-identical to rounds/stage-5.gltf (md5 verified); fresh render judge-scratch-NR6/71000225.png vs cache-NC5 nomination photos/text. Stage-5 fix addressed the prior largest discrepancy: main cut to 8.3 m deep, ridge lowered, one-storey rear dependency remodelled separately, portico deck + five Doric columns, blockhouse loopholes. Massing/roof 3.5 (main/blockhouse/connector/dependency all legible, main roof still bulky), openings/bays 3.0 (regular bays, blank dormer fronts), features 3.5 (portico/chimneys/dormers present, stone-frame split illegible under white paint), materials/color 4.0 (painted white, dark roof), footprint fit 3.0 (merged complex now fully explained but split inferred). No regression in bay rhythm; identity confident (exact name Robinson House, 10.9 m). Below pass bar on mean.
