---
nrhp_ref: '14001030'
name: Oklahoma A&M College Dairy Barn
state: oklahoma
county: payne
city: Stillwater
address: 2624 W. McElroy Rd.
gers_id: b5857d7a-df65-4285-9232-a511bec91a78
overture_version: 4
status: finished
held_reason: null
lon: -97.09223491
lat: 36.13169955
eave_height_m: 6.0
total_height_m: 9.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001030.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001030.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001030
sculpt: sculpt.py
anchor:
  lon: -97.09223491
  lat: 36.13169955
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000a013e74dea4558c0a71bcd36dc104240a013e74dea4558c0b48707deda104240a2ddd737e64558c0b48707deda104240a2ddd737e64558c07af18f08d7104240317e1af7e64558c07af18f08d7104240317e1af7e64558c034c1cb67d410424050166305e44558c034c1cb67d410424050166305e44558c0d90d36d0d7104240794d5997e44558c0d90d36d0d7104240794d5997e44558c0e93ea5efda104240c955d1c4e04558c0e93ea5efda104240c955d1c4e04558c023a70aa1de104240c68be0dae44558c023a70aa1de104240c68be0dae44558c033d879c0e110424096010c70e64558c033d879c0e110424096010c70e64558c023d51cc5de104240edc49bebea4558c023d51cc5de104240edc49bebea4558c05c6b949ae21042404b68dce5ec4558c05c6b949ae21042404b68dce5ec4558c0d90d36d0d710424046dfeef6ea4558c0d90d36d0d710424046dfeef6ea4558c0a71bcd36dc104240a013e74dea4558c0a71bcd36dc104240
  bbox:
  - -97.0925841
  - 36.1314821
  - -97.0918438
  - 36.1319154
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 14001030 — Oklahoma A&M College Dairy Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; text-led. No judge scores claimed; awaiting independent judge.

## Evidence

1948 Dairy Barn/Dairy Palace brick+steel, central transverse gambrel structure 170x42ft two stories ridge 30ft, four connected gambrel wings 118x35ft ridge 30ft in cardinal directions, 50ft gambrel grain-elevator section, two large cement silos north wing east, numerous rolling doors and 4/2 hopper windows, eductor fans on crowns, rounded dormers south wing. Text read, photos embedded in Text PDF.

## Match decision

Chosen GERS `b5857d7a-df65-4285-9232-a511bec91a78` v4, score 90.0, dist 0.0 m,
area 1448.2 m², sources ['Microsoft ML Buildings']. point-in-footprint score90 area1448.2 cross-shaped footprint 67x48m matches central+four wings.
Anchor = footprint ring vertex-mean (-97.09223491, 36.13169955), never the NRHP point
(-97.09212399999996, 36.131699000000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted 71.0×46.5 m block on footprint axes
   (u at 164.7°, front at +v bearing 180°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 6.0 m / total 9.15 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): hayloft door in front gable and entry cover; dormer/gable window on front. Addresses judge's largest discrepancy ("text-led evidence; unseen elevations and secondary detail regularised/simplified") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 14001030 Oklahoma A&M College Dairy Barn
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: text-led evidence; unseen elevations and secondary detail regularised/simplified
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1948 Dairy Barn/Dairy Palace brick+steel, central transverse gambrel structure 170x42ft two stories ridge 30ft, four connected gambrel wings 118x35ft ridge 30ft in cardinal directions, 50ft gambrel grain-elevator section, two large cement silos north wing east, numerous rolling doors and 4/2 hopper windows, eductor fans on crowns, rounded dormers south wing. Text read, photos embedded in Text PDF. Model: 1. Massing: footprint-rooted 71.0×46.5 m block on footprint axes (u at 164.7°, front at +v bearing 180°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled Match: score 90.0, dist 0.0 m, area 1448.2 m², sources ['Microsoft ML Buildings']. point-in-footprint score90 area1448.2 cross-shaped footprint 67x48m matches central+four wings. Anchor = footprint ring vertex-mean (-97.09223491, 36.13169955), never the NRHP point (-97.09212399999996, 36.131699000000026). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: residual: text-led evidence; unseen elevations and secondary detail regularised/simplified (mitigated by stage-5 openings, features credit; secondary detail remains simplified, footprint fit 4)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1948 Dairy Barn/Dairy Palace brick+steel, central transverse gambrel structure 170x42ft two stories ridge 30ft, four connected gambrel wings 118x35ft ridge 30ft in cardinal directions, 50ft gambrel grain-elevator section, two large cement silos north wing east, numerous rolling doors and 4/2 hopper windows, eductor Stage-5 fix components: hayloft, dormer (evidence-supported: hayloft, dormer; unsupported/generic: none); triangles 650->710, bbox [73.9, 15.2, 49.8]->[73.9, 15.2, 49.8] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
