---
nrhp_ref: '16000850'
name: Municipal Auditorium
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 201 North Walker Ave.
gers_id: 83b097ff-5078-4a0f-bd1f-1277c96a4e4e
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.52338839
lat: 35.4690862
eave_height_m: 17.0
total_height_m: 21.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000850.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000850.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000850
sculpt: sculpt.py
anchor:
  lon: -97.52338839
  lat: 35.4690862
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001f000000d18a146f896158c0f7eba93011bc4140ca935ade8b6158c07a9cb34f11bc4140f42911f28b6158c0d669ee320dbc4140789ed387896158c053b9e4130dbc41406cc207c0896158c02318625001bc4140e49c7d8a886158c0ac9f484101bc41408b993391886158c01e19abcdffbb4140e9a9c42b7f6158c024946357ffbb4140e5e72bed796158c036751e15ffbb414075ed66a1786158c0f96aa22a01bc4140a5710399786158c09f8f32e202bc414087890629786158c08d5253dc02bc4140f28414f2776158c0cf13cfd902bc4140a58ba8e4776158c0dfe819b105bc4140342f87dd776158c0f0f1ae1f07bc41408d32d1d6776158c01338239408bc414010b5c8d1776158c0ddf016a309bc41409f58a7ca776158c012746a1d0bbc41402efc85c3776158c047f7bd970cbc4140ab6285b6776158c0e658de550fbc4140da4246f6776158c0a59762580fbc4140450da661786158c0b7d4415e0fbc4140ab31d758786158c0dfa9db3411bc414063dbfd85796158c08b5d914e13bc414053b93fcd7f6158c0f0f4ef9f13bc41402e05ffb6826158c01aa2afc513bc4140932930ae826158c05ab9179815bc41403711a221886158c030968ede15bc4140912bf52c886158c09dc8827813bc41407870c163896158c014419c8713bc4140d18a146f896158c0f7eba93011bc4140
  bbox:
  - -97.5241666
  - 35.468722
  - -97.5229317
  - 35.4694174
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

# 16000850 — Municipal Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1936-37 Municipal Auditorium, five-story limestone+blond brick Art Deco, Civic Center, 6000-seat main auditorium, plaza in front (east, Walker Ave), Hall of Mirrors/Little Theatre wings. Nomination photos in text (interior viewed).

Cache: `cache-ok7-5/16000850-Text.pdf` + `16000850-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 83b097ff-5078-4a0f-bd1f-1277c96a4e4e v3, score 90.0, dist 0.0m, area 6895m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 76.5 over next candidate. awaiting judge; merged/complex footprint modelled as prism
Anchor = footprint ring vertex-mean (-97.52338839, 35.46908620), never the NRHP point
(-97.52349599999997, 35.469035000000076). Model frame u at -1.7°, model 111.7×74.5 m
centred (-14.9, -2.1) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 17.0 m / total 21.0 m from nomination
stories/dimensions and photo proportion. Wall [0.78, 0.7, 0.56, 1], roof
[0.42, 0.4, 0.38, 1], accent [0.35, 0.4, 0.42, 1], texture brick.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex: merged/complex footprint modelled as prism") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 16000850 Municipal Auditorium
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/4/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: footprint complex: merged/complex footprint modelled as prism
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1936-37 Municipal Auditorium, five-story limestone+blond brick Art Deco, Civic Center, 6000-seat main auditorium, plaza in front (east, Walker Ave), Hall of Mirrors/Little Theatre wings. Nomination photos in text (interior viewed). Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 83b097ff-5078-4a0f-bd1f-1277c96a4e4e v3, score 90.0, dist 0.0m, area 6895m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 76.5 over next candidate. awaiting judge; merged/complex footprint modelled as prism Anchor = footprint r Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (1 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: footprint complex: merged/complex footprint modelled as prism
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1936-37 Municipal Auditorium, five-story limestone+blond brick Art Deco, Civic Center, 6000-seat main auditorium, plaza in front (east, Walker Ave), Hall of Mirrors/Little Theatre wings. Nomination photos in text (interior viewed). Cache: `cache-ok7-5/16000850-Text.pdf` + `16000850-Photos.pdf` (sequential fetch, no Stage-5 fix components: reveals (evidence-supported: reveals; unsupported/generic: none); triangles 3174->3180, bbox [114.5, 21.0, 78.0]->[114.5, 21.0, 78.0] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
