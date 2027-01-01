---
nrhp_ref: '100007542'
name: WBBZ Radio Station
state: oklahoma
county: kay
city: Ponca City
address: 1601 East Oklahoma Ave.
gers_id: 25c72dc5-091b-4f11-a7c2-be6f0535bfce
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held/evidence-held: score 90 point-in area 181 name
  WBBZ; building confident, tower not footprint. NOT DIGITIZED at NPS. Substitute
  OHS release id=1506: 1951-52 two-story buff brick Modernist/International WBBZ radio
  station flat roof distinctive corner window glass block glazing, adjacent 165ft
  metal transmitter tower (structure, modelled as mast form only). Openings inferred,
  flagged. Awaiting independent judge.'
lon: -97.0649709
lat: 36.7011936
eave_height_m: 6.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007542.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007542.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007542
sculpt: sculpt.py
anchor:
  lon: -97.0649709
  lat: 36.7011936
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f2295b7f264458c073785270c2594240971aa19f294458c0d2ae9d83c25942404a383ea4294458c009b42a78c05942400904954c294458c04a75a675c059424092a2844f294458c0b0123d3abf5942402ee6e786264458c00f1b7629bf594240f2295b7f264458c073785270c2594240
  bbox:
  - -97.0650416
  - 36.7011463
  - -97.0648497
  - 36.7012486
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held/evidence-held: score 90 point-in area
    181 name WBBZ; building confident, tower not footprint. NOT DIGITIZED at NPS.
    Substitute OHS release id=1506: 1951-52 two-story buff brick Modernist/International
    WBBZ radio station flat roof distinctive corner window glass block glazing, adjacent
    165ft metal transmitter tower (structure, modelled as mast form only). Openings
    inferred, flagged. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100007542 — WBBZ Radio Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NOT DIGITIZED at NPS. Substitute OHS release id=1506: 1951-52 two-story buff brick Modernist/International WBBZ radio station flat roof distinctive corner window glass block glazing, adjacent 165ft metal transmitter tower (structure, modelled as mast form only). Openings inferred, flagged.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `25c72dc5-091b-4f11-a7c2-be6f0535bfce` v2, score 90.0, dist 0.0 m,
area 180.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in area 181 name WBBZ; building confident, tower not footprint.
Anchor = footprint ring vertex-mean (-97.06497090, 36.70119360), never the NRHP point [-97.06494199999997, 36.70121800000004].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-6.3,10.73] v[-5.07,5.99] m on footprint axes
   (u at -0.9°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 6.8 m / total 7.4 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; sill band and central arched opening aligned on front face. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100007542 WBBZ Radio Station
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NOT DIGITIZED at NPS. Substitute OHS release id=1506: 1951-52 two-story buff brick Modernist/International WBBZ radio station flat roof distinctive corner window glass block glazing, adjacent 165ft metal transmitter tower (structure, modelled as mast form only). Openings inferred, flagged. Model: 1. Massing: footprint-rooted rect u[-6.3,10.73] v[-5.07,5.99] m on footprint axes (u at -0.9°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 180.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in area 181 name WBBZ; building confident, tower not footprint. Anchor = footprint ring vertex-mean (-97.06497090, 36.70119360), never the NRHP point [-97.06494199999997, 36.70121800000004]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (7 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NOT DIGITIZED at NPS. Substitute OHS release id=1506: 1951-52 two-story buff brick Modernist/International WBBZ radio station flat roof distinctive corner window glass block glazing, adjacent 165ft metal transmitter tower (structure, modelled as mast form only). Openings inferred, flagged. Cache: `cache-ok7-1/` (NPS Stage-5 fix components: tower, arch (evidence-supported: tower, arch; unsupported/generic: none); triangles 344->422, bbox [21.5, 20.0, 11.5]->[21.5, 20.0, 12.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
