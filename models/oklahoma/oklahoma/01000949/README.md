---
nrhp_ref: 01000949
name: First Church of Christ, Scientist
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1200 N. Robinson Ave.
gers_id: 64202e86-b05a-4155-ae88-56f8a4f52b2c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.51931182
lat: 35.48520079
eave_height_m: 10.5
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000949.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000949.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000949
sculpt: sculpt.py
anchor:
  lon: -97.51931182
  lat: 35.48520079
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002600000023d7f26f3c6158c0fd4ffeee1dbe41405877876f3c6158c04ad3a0681ebe41409ff53af33c6158c0f6d445651ebe4140ab2a8fc93d6158c079573d601ebe41408dccc8c53d6158c0682096cd1cbe4140514f1f813f6158c0d965aec21cbe4140eb13e5773f6158c05ee0a8cb18be414086376bf03e6158c0b2de03cf18be414086376bf03e6158c06b60504b18be41400a302c7f3e6158c0d6a0794a18be41409fef02803e6158c053dc025317be414034283f4e3d6158c0959d7e5017be4140d508fd4c3d6158c09a6e23af18be4140e75f819e3c6158c0c4edd0b018be41407c3661b13c6158c00595a76219be41403a5edca13c6158c00595a76219be41403a5edca13c6158c0645529e219be4140829a10293c6158c0cf9552e119be4140829a10293c6158c058ef26ae19be4140be1182fa3b6158c0db430c8519be4140535e2ba13b6158c04684358419be4140d6b210783b6158c0eddc0fd319be4140ff31be793b6158c058d581621abe414070a5e8923b6158c0643b84961abe4140a6457d923b6158c08de843bc1abe41407d2590123b6158c0f8286dbb1abe4140e865b9113b6158c0e6d1e8691bbe4140a05a33e83a6158c0e6d1e8691bbe4140d6fac7e73a6158c0f72235481cbe414000a8870d3b6158c08ce20b491cbe414059abd1063b6158c0ceffab8e1cbe414071ed9f023b6158c0a4dc22d51cbe4140dc2dc9013b6158c00f79701c1dbe414006ad76033b6158c0e555e7621dbe4140b8ca13083b6158c0bb325ea91dbe4140f486a00f3b6158c0fd4ffeee1dbe4140175d83633b6158c0d3d050ed1dbe414023d7f26f3c6158c0fd4ffeee1dbe4140
  bbox:
  - -97.519501
  - 35.4850865
  - -97.5192203
  - 35.485303
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000949 — First Church of Christ, Scientist

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF contact sheet viewed)

Three-story brick/limestone Classical church, essentially square/cross plan, flat roof with shallow pediments, massive octagonal skylight dome, pedimented central bay, four Ionic columns, three doors, stained glass and tall northeast vent shaft; nomination photos viewed. Mapillary not used.

## Match decision

Chosen GERS `64202e86-b05a-4155-ae88-56f8a4f52b2c` v2, score 35.3, margin 3.3 over next coordinator candidate, dist 4.7 m, area 405.8 m2, Overture name
null, sources ["Esri Community Maps", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.51931182, 35.48520079), never the NRHP point
([-97.51941655899998, 35.48534093500007]). Identity/evidence flags: identity confident; small score margin resolved by church size/form.

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.5 x 21.1 m frame at 0.8 degrees
   (footprint fill 0.67), roof/massing form `domechurch` from the evidence above.
2. Openings/features: 5-bay principal rhythm and 3-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.82, 0.78, 0.68, 1], roof [0.55, 0.58, 0.6, 1], accent [0.25, 0.42, 0.52, 1], texture `stone`.
Heights eave 10.5 m / total 16.5 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 01000949 First Church of Christ, Scientist
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Three-story brick/limestone Classical church, essentially square/cross plan, flat roof with shallow pediments, massive octagonal skylight dome, pedimented central bay, four Ionic columns, three doors, stained glass and tall northeast vent shaft; nomination photos viewed. Model: 1. Massing: footprint-rooted 22.5 x 21.1 m frame at 0.8 degrees (footprint fill 0.67), roof/massing form `domechurch` from the evidence above. 2. Openings/features: 5-bay principal rhythm and 3-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/tow Match: score 35.3, margin 3.3 over next coordinator candidate, dist 4.7 m, area 405.8 m2, Overture name null, sources ["Esri Community Maps", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.51931182, 35.48520079), never  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3/3.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Three-story brick/limestone Classical church, essentially square/cross plan, flat roof with shallow pediments, massive octagonal skylight dome, pedimented central bay, four Ionic columns, three doors, stained glass and tall northeast vent shaft; nomination photos Stage-5 fix components: pilaster, transom_sill, parapet (evidence-supported: none; unsupported/generic: pilaster, transom_sill, parapet); triangles 1082->1096, bbox [23.4, 18.0, 23.5]->[23.4, 18.0, 23.5] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
