---
nrhp_ref: '82004978'
name: Santa Fe, Prescott and Phoenix Railroad Depot
state: arizona
county: yavapai
city: Prescott
address: Cortez St.
gers_id: eb6f31ca-7bc7-4b0b-8019-96809d765650
overture_version: 2
status: finished
held_reason: null
lon: -112.46854972
lat: 34.54542613
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004978.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004978.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004978
sculpt: sculpt.py
anchor:
  lon: -112.46854972
  lat: 34.54542613
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f08c11e4fb1d5cc023e6481dd345414070af71a2021e5cc0712da40dd145414011c1ddfe011e5cc00fc29261cb45414014387e4dfb1d5cc06d7cdc6dcd454140b5746094fb1d5cc0a241afe4cf454140b6f0619bf91d5cc09bf4087fd04541404bf553d2f91d5cc02300ee68d2454140913fbdbefb1d5cc07d4befd1d1454140f08c11e4fb1d5cc023e6481dd3454140
  bbox:
  - -112.4689108
  - 34.5452692
  - -112.4683598
  - 34.5455052
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004978 — Santa Fe, Prescott and Phoenix Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate.

## Evidence (Section 7 read; Photos PDF viewed)

1907 Mission Revival depot, plastered concrete 100x35ft, medium pressed-metal gable simulating mission tile, stepped curvilinear gable parapets, 12ft veranda all around with corner arched portals, cross-gable center projecting N5ft/S12ft, 1-story east wing 20x34ft, central double doors, 5 upper windows in recessed panel, semicircular niche, Doric columns, iron railing, PRESCOTT sign north, plain chimneys in E/W gables. North facade photo viewed. NPS Text+Photos PDFs cached in tranche cache-az5-2; Mapillary not used.

## Match decision

Chosen GERS `eb6f31ca-7bc7-4b0b-8019-96809d765650` v2, score 130.9, dist 0.0 m,
area 816.3 m², sources OpenStreetMap, Microsoft ML Buildings. score130.9 point-in + name-sim0.63; 816m2 incl veranda/wing.
Identity: identity confident: point-in + name; second Santa Fe Depot footprint nearby rejected as duplicate/merged.
Anchor = footprint ring vertex-mean (-112.46854972, 34.54542613), never the NRHP point [-112.46869589299996, 34.545298040000034].

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks on footprint axes (u at 10.4°),
   roof/porch/tower massing per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (not bbox), porches attached.
3. Refinement: bands/cornices, rails, signage bands (lettering not modelled), chimneys/dormers only where documented/photographed.

Palette wall [0.9, 0.85, 0.74, 1] / roof [0.6, 0.32, 0.22, 1] / accent [0.22, 0.34, 0.34, 1], texture stucco, from
documented materials (B&W photos; colour inferred from material, flagged).
Heights eave 7.0 m / total 9.8 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Independent judge — 82004978 Santa Fe, Prescott and Phoenix Railroad Depot

Scores: 3.5/3.5/4/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: veranda columns are sparse and its flat roof/edge rails read heavier than the 12 ft covered veranda in the north photo
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Pass bar: mean>=3.5, none<3, footprint>=3. Judge did not sculpt this building.
Evidence: nomination Section 7 text and Photos PDF from cache-az5-2, README match
decision, and stage-3 candidate render (candidate.gltf hash equals rounds/stage-3.gltf;
flat renderer ignores wall texture, so materials judged from palette/texture in sculpt.py/README).

Critique: Cross-gable centre projecting N/S, stepped curvilinear parapets, veranda all around with corner arched portals, east wing, central double doors, five upper windows, niche disc, sign band (lettering not modelled) and E/W gable chimneys match text/photo. Plaster/mission-tile palette appropriate; footprint point-in/name, 816 m2 incl. veranda/wing.

Regression/detail check: Stage1->3 adds parapet steps/chimneys/sign band/rails; openings remain regular. Rails at veranda roof edge are the detail to verify against iron-railing evidence; PRESCOTT lettering correctly not invented as geometry.
