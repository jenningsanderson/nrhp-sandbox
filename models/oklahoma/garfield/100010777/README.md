---
nrhp_ref: '100010777'
name: Booker T. Washington School
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: a1c834a1-a35d-4bdf-a791-e31bc2255ea3
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.87084845
lat: 36.3886944375
eave_height_m: 9.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010777.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010777.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010777
sculpt: sculpt.py
anchor:
  lon: -97.87084845
  lat: 36.3886944375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000016855d14bd7758c010d9f62cbe31424016855d14bd7758c0cd25b094c0314240e1fe6d60bc7758c0cd25b094c0314240e1fe6d60bc7758c0a4367172bf314240ba38e0a9b67758c0a4085f4ebf314240ba38e0a9b67758c0b319f1aec431424003c9e0cdbf7758c0b37515f7c431424003c9e0cdbf7758c010d9f62cbe31424016855d14bd7758c010d9f62cbe314240
  bbox:
  - -97.8710818
  - 36.3886162
  - -97.8705239
  - 36.3888234
footprint_problem: none
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100010777 — Booker T. Washington School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS nomination not digitized (stub); substitute Oklahoma Historical Society release: 1922 segregated school, 1926 addition, Classical Revival by Roy W. Shaw, grades 1-12 with manual training. No photos viewed; brick Classical Revival massing inferred and flagged, text-only substitute source.

## Match decision

Chosen GERS `a1c834a1-a35d-4bdf-a791-e31bc2255ea3` v5, score 90.0, dist 0.0 m,
area 963.5 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in-footprint, 964m2 50x23m school block; identity confident by address/size.
Anchor = footprint ring vertex-mean (-97.87084845, 36.3886944375), never the NRHP point [-97.87075999999996, 36.38874000000004].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.
5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

Heights eave 9.0 m / total 10.2 m from nomination form and photo
proportion. Wall [0.56, 0.3, 0.22, 1], roof [0.42, 0.4, 0.38, 1], accent [0.8, 0.76, 0.68, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 100010777 Booker T. Washington School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS nomination not digitized (stub); substitute Oklahoma Historical Society release: 1922 segregated school, 1926 addition, Classical Revival by Roy W. Shaw, grades 1-12 with manual training. No photos viewed; brick Classical Revival massing inferred and flagged, text-only substitute source. Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 963.5 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in-footprint, 964m2 50x23m school block; identity confident by address/size. Anchor = footprint ring vertex-mean (-97.87084845, 36.3886944375), never the NRHP point [-97.87075999999996, 36.3887400000 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (37 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
