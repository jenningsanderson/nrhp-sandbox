---
nrhp_ref: 78002653
name: Price Tavern/Braffet Block
state: utah
county: carbon
city: Price
address: E. 100 South and Carbon Ave.
gers_id: 9c55e6e2-0832-4cd7-ab34-3ddcdefb70fa
overture_version: 1
status: held
lon: -110.81071969999999
lat: 39.597828675
eave_height_m: 7.0
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002653.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002653.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002653
anchor:
  lon: -110.81071969999999
  lat: 39.597828675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e110058edfb35bc03de87ef387cc4340a8cbbd1be6b35bc0f01c250a88cc434055e46b2ae6b35bc087eea36483cc434034f8567fdfb35bc02285573783cc4340e110058edfb35bc03de87ef387cc4340
  bbox:
  - -110.8109232
  - 39.5977544
  - -110.8105162
  - 39.5979016
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 78002653 — Price Tavern/Braffet Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1911 concrete/stucco Price Tavern/Braffet Block, red tile roof, full basement + first floor + partial U-shaped second floor (hotel rooms west/south/east), tin columns/cornice with Craftsman brackets and dentils west+south, leaded-glass band below cornice, casement windows, angled SW corner ~120 deg for Carbon Ave/railroad geometry. Photos pp.1-4 viewed: hipped tile roof, storefront ground floor, regular upper windows.

## Match decision

Top candidate score 34.3, 5.7 m, 547.7 m2 34.9x16.3 m; margin large. Identity held only for angled-corner trace simplification.
Anchor = footprint ring vertex-mean (-110.81071969999999, 39.597828675), never the NRHP
point [-110.81075599999997, 39.59770643500008]. Footprint 547.7 m2, dist 5.7 m,
score 34.3, sources ['OpenStreetMap'], name None.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 7.0 m, total 8.4 m. Eave 7.0/hip top 8.4 m (2 stories + tile hip) from photos; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: angled SW corner cut (diagonal storefront face), partial U second floor stepped back on south with terrace parapet, tin columns west+south, bracket/dentil cornice, leaded band, storefront rhythm; red tile hip overhang reduced visually by cornice. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 78002653 (carbon)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Rectangular box loses the angled SW corner and U-shaped partial second floor; cornice/columns/leaded band are not readable.
footprintProblem: unsure-match

Fix instructions: Cut ~120-degree SW corner, step second floor as partial U, add tin columns/cornice with brackets/dentils west+south, leaded band, storefront rhythm; keep red tile hip but reduce slab overhang.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Angled SW corner and partial-U second floor still do not read clearly; red tile hip dominates and tin columns/cornice/leaded band are thin lines.
footprintProblem: unsure-match
Regression check: Improved vs stage-3 (storefront rhythm, cornice band, darker glass); no irregular openings added.
