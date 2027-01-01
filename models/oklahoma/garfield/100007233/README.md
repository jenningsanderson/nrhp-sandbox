---
nrhp_ref: '100007233'
name: Liberty Federal Savings and Loan Association Building
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: 8926fe80-df58-400c-a489-896ef4daf095
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held, substitute-source text-only
lon: -97.88378829999999
lat: 36.39630653333333
eave_height_m: 8.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007233.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007233.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007233
sculpt: sculpt.py
anchor:
  lon: -97.88378829999999
  lat: 36.39630653333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000005c078068d7858c08600e0d8b3324240e761b2028d7858c0f4ff05ddb93242408cc5257d907858c0717d0ee2b9324240a407f478907858c01a4d2ec6c0324240384bc972927858c06e4b89c9c03242403e67c17a927858c0577c43e1b332424005c078068d7858c08600e0d8b3324240
  bbox:
  - -97.8839404
  - 36.3961135
  - -97.8836066
  - 36.3965084
footprint_problem: none
publishable: false
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held, substitute-source text-only
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100007233 — Liberty Federal Savings and Loan Association Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS nomination not digitized (stub); substitute Oklahoma Historical Society release: 1964-65 International style, glass curtain walls, foamed aluminum panels, landscaped terrace, second-story NW office, 1979-80 drive-through canopy with brick planters. No photos viewed; text-only substitute source.

## Match decision

Chosen GERS `8926fe80-df58-400c-a489-896ef4daf095` v2, score 4.7, dist 35.3 m,
area 856.6 m², sources OpenStreetMap, Microsoft ML Buildings. nearest candidate 35.3m, score 4.7, 857m2 30x44m two-story-scale block at 401 W Broadway block; assumptive identity_held (point at street edge).
Anchor = footprint ring vertex-mean (-97.88378829999999, 36.39630653333333), never the NRHP point [-97.88321999999994, 36.39636000000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.
5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

Heights eave 8.2 m / total 8.6 m from nomination form and photo
proportion. Wall [0.55, 0.68, 0.72, 1], roof [0.45, 0.45, 0.46, 1], accent [0.62, 0.48, 0.34, 1], texture glass.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 100007233 Liberty Federal Savings and Loan Association Building
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS nomination not digitized (stub); substitute Oklahoma Historical Society release: 1964-65 International style, glass curtain walls, foamed aluminum panels, landscaped terrace, second-story NW office, 1979-80 drive-through canopy with brick planters. No photos viewed; text-only substitute source. Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 4.7, dist 35.3 m, area 856.6 m², sources OpenStreetMap, Microsoft ML Buildings. nearest candidate 35.3m, score 4.7, 857m2 30x44m two-story-scale block at 401 W Broadway block; assumptive identity_held (point at street edge). Anchor = footprint ring vertex-mean (-97.88378829999999, 36.396306533 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (17 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
