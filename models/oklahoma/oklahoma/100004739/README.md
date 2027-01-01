---
nrhp_ref: '100004739'
name: Oklahoma National Guard Armory
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 200 NE 23rd St.
gers_id: bb82cf58-5642-448d-bd3e-e43711c6f84d
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.5092238
lat: 35.49248202
eave_height_m: 13.5
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004739.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004739.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004739
sculpt: sculpt.py
anchor:
  lon: -97.5092238
  lat: 35.49248202
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000001a52a0aa9d6058c02199695611bf41401a52a0aa9d6058c00ba249bd02bf41407bd976da9a6058c00ba249bd02bf4140c9a4d0c39a6058c047228f3b00bf4140874215489a6058c07dab1a2900bf4140874215489a6058c04a343795fbbe4140374591ff936058c04a343795fbbe4140915fe40a946058c07dab1a2900bf414043ae2f6d936058c07dab1a2900bf4140ea93dc61936058c076b4609802bf4140bcd3f8e0906058c0402bd5aa02bf4140bcd3f8e0906058c08cab803111bf41405bd9f456936058c02d4723fa10bf41405bd9f456936058c0f0c6dd7b13bf4140915fe40a946058c0ba3d528e13bf4140ea793716946058c02b07697c15bf4140ed38341b9a6058c0bff451a115bf4140ed38341b9a6058c0ba6b64b213bf414087b542a29a6058c0ba6b64b213bf4140e0cf95ad9a6058c02199695611bf41401a52a0aa9d6058c02199695611bf4140
  bbox:
  - -97.5096232
  - 35.4920527
  - -97.5088427
  - 35.4928476
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004739 — Oklahoma National Guard Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed)

Three-story blonde-brick armory with central drill-floor block about 135x185 ft, low-sloping barrel roof, flat-roof one/two-story projections, cast-stone parapet caps, steel multi-light industrial windows, corner stair towers, two-story north front projection with centered entrance, garage doors and flagpole. Mapillary not used.

## Match decision

Chosen GERS `bb82cf58-5642-448d-bd3e-e43711c6f84d` v3, score 90.0, margin 90.0 over next coordinator candidate, dist 0.0 m, area 4897.6 m2, Overture name
null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.50922380, 35.49248202), never the NRHP point
([-97.50924299999997, 35.49258800000007]). Identity/evidence flags: identity confident; complex footprint; barrel roof stepped.

## Model / stages / palette / heights

1. Massing: footprint-rooted 84.2 x 67.8 m frame at 90.0 degrees
   (footprint fill 0.79), roof/massing form `armory` from the evidence above.
2. Openings/features: 13-bay principal rhythm and 3-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.76, 0.64, 0.46, 1], roof [0.48, 0.46, 0.44, 1], accent [0.82, 0.78, 0.68, 1], texture `brick`.
Heights eave 13.5 m / total 15.0 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; service/garage bay door with header on front; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("render: hollow frame/roof grid, armory walls and openings largely missing") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100004739 Oklahoma National Guard Armory
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2.5/2.5/2.5/3.5/3 = 2.80
Verdict: HELD
Largest discrepancy: render: hollow frame/roof grid, armory walls and openings largely missing
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Three-story blonde-brick armory with central drill-floor block about 135x185 ft, low-sloping barrel roof, flat-roof one/two-story projections, cast-stone parapet caps, steel multi-light industrial windows, corner stair towers, two-story north front projection with centered entrance, garage doors and flagpole. Model: 1. Massing: footprint-rooted 84.2 x 67.8 m frame at 90.0 degrees (footprint fill 0.79), roof/massing form `armory` from the evidence above. 2. Openings/features: 13-bay principal rhythm and 3-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/tower Match: score 90.0, margin 90.0 over next coordinator candidate, dist 0.0 m, area 4897.6 m2, Overture name null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.50922380, 35.49248202), never the  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2.5/3/3/3.5/3 = 3.00
Verdict: HELD
Largest discrepancy: render: hollow frame/roof grid, armory walls and openings largely missing
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Three-story blonde-brick armory with central drill-floor block about 135x185 ft, low-sloping barrel roof, flat-roof one/two-story projections, cast-stone parapet caps, steel multi-light industrial windows, corner stair towers, two-story north front projection with centered entrance, garage doors and Stage-5 fix components: tower, service, parapet, pilaster (evidence-supported: tower, service, parapet; unsupported/generic: pilaster); triangles 2254->2338, bbox [73.0, 14.7, 84.4]->[73.0, 15.0, 84.4] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
