---
nrhp_ref: '100002217'
name: Dunbar Elementary School
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1432 Northeast Seventh St.
gers_id: 9c685bae-6e90-47b5-9568-0eef41ffe93d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.4864874
lat: 35.47458248
eave_height_m: 9.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002217.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002217.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002217
sculpt: sculpt.py
anchor:
  lon: -97.4864874
  lat: 35.47458248
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001e000000e59d43192a5f58c066f2727dc4bc4140e59d43192a5f58c0f07f91e1c2bc4140343c07e0305f58c0de70c4ffc2bc41408e565aeb305f58c08166c691bdbc4140d36064132a5f58c093759373bdbc41403280a6142a5f58c0b68df5c3bebc4140c123850d2a5f58c09db58075c1bc41405c4aa7bf285f58c0cd391d6dc1bc4140e5e896c2285f58c03e51233ec1bc414039d384ed275f58c0cd0b0b49c1bc4140b63984e0275f58c086376bf0bebc4140b2b6ce64245f58c0a4ac3a06bfbc4140b2b6ce64245f58c03e51233ec1bc414083948e28235f58c0af963b33c1bc414000fb8d1b235f58c071bf8ddebabc4140fb9fb250215f58c0e80995c9babc41405ad6fd63215f58c09ea74b10bfbc4140ba884a7e1f5f58c0c2210a1cbfbc414073abd6781f5f58c087f5ebf3bdbc4140d35d23931d5f58c087f5ebf3bdbc4140b5ff5c8f1d5f58c086376bf0bebc4140df81a6ca1c5f58c0c8f8e6edbebc4140df81a6ca1c5f58c010d9f62cbebc4140cf81e508195f58c0ec5e3821bebc414088a47103195f58c034fdc863bcbc41408ef11769185f58c0c3b7b06ebcbc41400b6f206e185f58c0d69ea39fbabc4140ee1692dd165f58c05f549cb4babc4140f44993f7165f58c0dd3c7a68c4bc4140e59d43192a5f58c066f2727dc4bc4140
  bbox:
  - -97.4873608
  - 35.4744453
  - -97.4857706
  - 35.4747464
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002217 — Dunbar Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed)

Mostly two-story red-brick Classical Revival school, flat roof with stone parapet caps, 350 ft north facade, 122 ft metal-clad gymnasium at west set back about 15 ft, limestone/precast accents, stone entrances, basket-weave brick panels and banks of five windows. Mapillary not used.

## Match decision

Chosen GERS `9c685bae-6e90-47b5-9568-0eef41ffe93d` v1, score 90.0, margin 90.0 over next coordinator candidate, dist 0.0 m, area 2878.2 m2, Overture name
null, sources ["OpenStreetMap"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.48648740, 35.47458248), never the NRHP point
([-97.48633399999994, 35.47465900000003]). Identity/evidence flags: identity confident; long complex footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 121.1 x 27.7 m frame at 179.9 degrees
   (footprint fill 0.60), roof/massing form `dunbar` from the evidence above.
2. Openings/features: 15-bay principal rhythm and 2-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.55, 0.3, 0.24, 1], roof [0.38, 0.36, 0.35, 1], accent [0.82, 0.78, 0.68, 1], texture `brick`.
Heights eave 9.5 m / total 10.5 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex per README match record; modelled portion/identity needs footprint verification") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100002217 Dunbar Elementary School
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: footprint complex per README match record; modelled portion/identity needs footprint verification
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Mostly two-story red-brick Classical Revival school, flat roof with stone parapet caps, 350 ft north facade, 122 ft metal-clad gymnasium at west set back about 15 ft, limestone/precast accents, stone entrances, basket-weave brick panels and banks of five windows. Model: 1. Massing: footprint-rooted 121.1 x 27.7 m frame at 179.9 degrees (footprint fill 0.60), roof/massing form `dunbar` from the evidence above. 2. Openings/features: 15-bay principal rhythm and 2-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/tow Match: score 90.0, margin 90.0 over next coordinator candidate, dist 0.0 m, area 2878.2 m2, Overture name null, sources ["OpenStreetMap"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.48648740, 35.47458248), never the NRHP point ([-97.486333999 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: footprint complex per README match record; modelled portion/identity needs footprint verification
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Mostly two-story red-brick Classical Revival school, flat roof with stone parapet caps, 350 ft north facade, 122 ft metal-clad gymnasium at west set back about 15 ft, limestone/precast accents, stone entrances, basket-weave brick panels and banks of five Stage-5 fix components: parapet, reveals (evidence-supported: parapet, reveals; unsupported/generic: none); triangles 1814->1824, bbox [121.5, 11.7, 29.4]->[121.5, 11.7, 29.4] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
