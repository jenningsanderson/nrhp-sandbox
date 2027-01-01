---
nrhp_ref: '76001571'
name: Colcord Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: Robinson and Sheridan
gers_id: 2aa4690a-8811-4f91-a995-013a9414bb3a
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: score 49.7 name-sim ''Colcord Hotel'' 5.8m;
  footprint includes annex mass. Awaiting judge.'
lon: -97.51674657
lat: 35.46685192
eave_height_m: 38.5
total_height_m: 40.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001571.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001571.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001571
sculpt: sculpt.py
anchor:
  lon: -97.51674657
  lat: 35.46685192
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000aa4e626b116158c0ad5681b5c5bb4140313d06d0146158c06bc317dcc5bb4140b4d606dd146158c097c4fe57c2bb41403dba1116156158c05503835ac2bb4140efd7ae1a156158c0c1a50815c1bb4140cc35165e136158c038f00f00c1bb4140794ec46c136158c09fdb95a7bdbb414026ac8db1136158c05d1a1aaabdbb41404f4244c5136158c019ae0e80b8bb41401c83a9c10f6158c07ebb3665b8bb4140285f75890f6158c05f01f15fc5bb4140759dfccc0f6158c0b3ff4b63c5bb4140167ebacb0f6158c0b9605fa1c5bb414081bee3ca0f6158c02a30ae02c6bb414080cfb469116158c01e26d016c6bb4140aa4e626b116158c0ad5681b5c5bb4140
  bbox:
  - -97.5169131
  - 35.4665648
  - -97.5165733
  - 35.4669827
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: score 49.7 name-sim ''Colcord Hotel''
    5.8m; footprint includes annex mass. Awaiting judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001571 — Colcord Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1910 Colcord Building, 12-story white Sullivanesque tower by William A. Wells, vertical continuity, organic ornament at entrances/lower parts, gleaming white masonry. Photo viewed: 12 floors, paired windows, ornate cornice, two-story base with large openings.

Cache: `cache-ok7-5/76001571-Text.pdf` + `76001571-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 2aa4690a-8811-4f91-a995-013a9414bb3a v2, score 49.7, dist 5.8m, area 1107m2, sources ['OpenStreetMap'], evidence ['dist 5.8m', "name-sim 0.62 'Colcord Hotel'"], margin 26.5 over next candidate. identity_held: score 49.7 name-sim 'Colcord Hotel' 5.8m; footprint includes annex mass. Awaiting judge.
Anchor = footprint ring vertex-mean (-97.51674657, 35.46685192), never the NRHP point
(-97.51689382899997, 35.46664736400004). Model frame u at 88.4°, model 46.2×30.4 m
centred (-8.5, -0.2) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 38.5 m / total 40.0 m from nomination
stories/dimensions and photo proportion. Wall [0.84, 0.82, 0.78, 1], roof
[0.42, 0.4, 0.38, 1], accent [0.55, 0.48, 0.4, 1], texture ashlar.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: score 49.7 name-sim 'Colcord Hotel' 5.8m; footprint includes annex mass.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 76001571 Colcord Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: score 49.7 name-sim 'Colcord Hotel' 5.8m; footprint includes annex mass.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1910 Colcord Building, 12-story white Sullivanesque tower by William A. Wells, vertical continuity, organic ornament at entrances/lower parts, gleaming white masonry. Photo viewed: 12 floors, paired windows, ornate cornice, two-story base with large openings. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 2aa4690a-8811-4f91-a995-013a9414bb3a v2, score 49.7, dist 5.8m, area 1107m2, sources ['OpenStreetMap'], evidence ['dist 5.8m', "name-sim 0.62 'Colcord Hotel'"], margin 26.5 over next candidate. identity_held: score 49.7 name-sim 'Colcord Hotel' 5.8m; footprint includes annex mass. Awaiti Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: score 49.7 name-sim 'Colcord Hotel' 5.8m; footprint includes annex mass.
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1910 Colcord Building, 12-story white Sullivanesque tower by William A. Wells, vertical continuity, organic ornament at entrances/lower parts, gleaming white masonry. Photo viewed: 12 floors, paired windows, ornate cornice, two-story base with large openings. Cache: `cache-ok7-5/76001571-Text.pdf` + Stage-5 fix components: reveals (evidence-supported: reveals; unsupported/generic: none); triangles 7652->7658, bbox [32.0, 38.5, 47.3]->[32.0, 38.5, 47.3] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
