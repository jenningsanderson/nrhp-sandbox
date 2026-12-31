---
nrhp_ref: '78003222'
name: Day House
state: arizona
county: yavapai
city: Prescott
address: 212 E. Gurley
gers_id: 1441e960-31b4-49ea-b3db-bd0506746046
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.4668798
lat: 34.54214465
eave_height_m: 3.8
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003222.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003222.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003222
sculpt: sculpt.py
anchor:
  lon: -112.4668798
  lat: 34.54214465
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009930f54ee01d5cc05365cee9684541408cc11e6ee21d5cc06ba79ce56845414045e4aa68e21d5cc0390e17146145414052538149e01d5cc022cc4818614541409930f54ee01d5cc05365cee968454140
  bbox:
  - -112.4669452
  - 34.5420251
  - -112.4668144
  - 34.5422642
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003222 — Day House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity_held: assumptive nearest, awaiting re-judge. No judge scores claimed.

## Evidence

Day House octagon: one-story masonry octagonal plan, square entry extending from south facade, octagonal chimney at roof center, hipped roof except pitched entry segment, Gothic gable tie/eave brackets/tracery, Italianate segmental arches over windows/doors, later frame rear addition. Inventory text + photo viewed.

## Match decision

Chosen GERS `1441e960-31b4-49ea-b3db-bd0506746046` v2, score 21.0, dist 19.0 m,
area 313.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Nearest 313.2m2 at 19m includes octagon+rear addition (12x26.4m); modelled octagon front + rear addition within footprint, identity_held assumptive.
Anchor = footprint ring vertex-mean (-112.46687980, 34.54214465), never the NRHP point [-112.46710243799998, 34.541915017000065].

## Model / stages / palette / heights

1. Massing: modelled 11×20 m block on footprint axes (u at 0°, front at +v, centre offset 0,-2 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.8, 0.74, 0.62, 1], roof [0.44, 0.38, 0.32, 1], accent [0.24, 0.22, 0.2, 1], texture stucco — from evidence, not generic tan.

Heights eave 3.8 m / total 6.6 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

5. Fix round (stage-5, awaiting re-judge): roof eave overhang trimmed to the octagon (entry/rear roofs likewise), segmental-arch windows on every octagon face, Gothic eave brackets on all faces, tracery mullion/roundel at the entry, central chimney now octagonal.

## Judge reviews

# Judge — 78003222 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: roof overhang/eaves exaggerated over octagon; Gothic brackets/tracery and segmental-arch rhythm weak
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Octagonal plan, central octagonal chimney, square south entry and rear addition are legible and footprint includes octagon+addition. Arched opening present. Masonry palette apt; detail pass needed on eave brackets.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3/3.5/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: octagon reads elongated under oversize eave; segmental-arch openings oversized and Gothic brackets/tracery tiny
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Candidate verified identical to rounds/stage-5.gltf and compared with rounds/stage-3.gltf renders (pipeline/render_gltf_png.py) against cached nomination Section 7 text/photos in cache-az5-0. Renderer is tan/texture-blind, so materials judged from README palette/texture; painter's-algorithm triangle artefacts not scored as geometry except where noted as overlapping bay geometry.

Critique / regression / detail check: Trimmed eaves, arches on faces, brackets and octagonal central chimney improve stage-3; entry/rear addition distinct. Chimney form correct, no spire/finial confusion.
