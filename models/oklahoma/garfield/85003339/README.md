---
nrhp_ref: '85003339'
name: Kaufman, H. L., House
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: 5824ddaa-a639-48fd-b4fe-93564b43c673
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held
lon: -97.89923160000001
lat: 36.395325625
eave_height_m: 6.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003339.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003339.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003339
sculpt: sculpt.py
anchor:
  lon: -97.89923160000001
  lat: 36.395325625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000c83e8ff8b7958c07afeb4519d324240110cd6ee8d7958c07afeb4519d324240c3407c058e7958c0d7bdbacf96324240beb78e168c7958c0d78fa8ab963242400c83e8ff8b7958c07afeb4519d324240
  bbox:
  - -97.8992933
  - 36.3952231
  - -97.8991699
  - 36.395426
footprint_problem: none
publishable: false
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003339 — Kaufman, H. L., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1923 Spanish Colonial Revival: white stucco two-story, low red-tile hip roof and porch roofs, arched windows/entry, one-story north wing, south arcaded porch, iron balconets, decorative chimney pots. Photos viewed (east front, south).

## Match decision

Chosen GERS `5824ddaa-a639-48fd-b4fe-93564b43c673` v5, score 21.3, dist 18.7 m,
area 234.8 m², sources OpenStreetMap, Microsoft ML Buildings. nearest 18.7m score 21.3, 235m2 house south of Maine St point, west neighbour rejected by address order; assumptive identity_held.
Anchor = footprint ring vertex-mean (-97.89923160000001, 36.395325625), never the NRHP point [-97.89918872499999, 36.395595204000074].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.
5. Judge fix (stage 5): documented porch/portico: paired columns, flat porch roof and entablature band at central entry; sill band and central arched opening aligned on front face; balcony/veranda/screen railing rhythm with head band; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: identity_held") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 6.6 m / total 8.4 m from nomination form and photo
proportion. Wall [0.93, 0.9, 0.84, 1], roof [0.62, 0.3, 0.22, 1], accent [0.35, 0.28, 0.24, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 85003339 Kaufman, H. L., House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1923 Spanish Colonial Revival: white stucco two-story, low red-tile hip roof and porch roofs, arched windows/entry, one-story north wing, south arcaded porch, iron balconets, decorative chimney pots. Photos viewed (east front, south). Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 21.3, dist 18.7 m, area 234.8 m², sources OpenStreetMap, Microsoft ML Buildings. nearest 18.7m score 21.3, 235m2 house south of Maine St point, west neighbour rejected by address order; assumptive identity_held. Anchor = footprint ring vertex-mean (-97.89923160000001, 36.395325625), never the  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (15 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds documented porch/portico: paired columns, flat porch roof and entablature band at central entry; sill band and central arched opening aligned on front face; balcony/veranda/screen railing rhythm with head band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
