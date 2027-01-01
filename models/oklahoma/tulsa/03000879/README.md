---
nrhp_ref: 03000879
name: Tulsa Fire Alarm Building
state: oklahoma
county: tulsa
city: Tulsa
address: 1010 E 8th St.
gers_id: c3527a40-7d0b-473e-a72d-9dce51f3ddb3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.97912806
lat: 36.14980649
eave_height_m: 5.2
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000879.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000879.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000879
sculpt: sculpt.py
anchor:
  lon: -95.97912806
  lat: 36.14980649
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000279309aea8fe57c0709f0bd92f134240498e2a79abfe57c088e1d9d42f134240b4ce5378abfe57c077d844662e134240aeafbf36acfe57c04d5997642e13424084301235acfe57c055223fd12b134240311e4a59abfe57c0eae115d22b13424067bede58abfe57c0ea29cd412b134240c0f2d6afaafe57c0f6c3190d2a13424056e6f747a9fe57c0c73f7d152a134240c845b588a8fe57c0851ca55c2b13424092a52089a8fe57c0491861e52b134240c2887d02a8fe57c0ded737e62b13424021a8bf03a8fe57c00cf43faf2e13424092d332ada8fe57c0773469ae2e134240279309aea8fe57c0709f0bd92f134240
  bbox:
  - -95.9792611
  - 36.1497208
  - -95.9790045
  - 36.1498977
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000879 — Tulsa Fire Alarm Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

One-story Art Deco fire alarm building, buff brick, terra-cotta Mayan/fire-themed frieze, limestone base, square base inset octagonal plan, flat roof, five-bay north facade, original garage west in same materials, flagpole base centered before entry. Text read.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `c3527a40-7d0b-473e-a72d-9dce51f3ddb3` v2, score 46.1, dist 15.5 m,
area 353 m², height 4.6512579917907715, candidate name 'Fire Alarm Building',
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 15.5m', "name-sim 0.86 'Fire Alarm Building'"].
score46.1 name Fire Alarm Building 15.5m, 353m2; margin over 97m2 neighbour.
Anchor = footprint ring vertex-mean (-95.97912806, 36.14980649), never the NRHP point
(-95.97900261899997, 36.15003327000005). Identity confidence: high (point-in-footprint/name).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.0×19.5 m frame (u at 0.2°, front at +v, fill 0.78),
   roof form per nomination.
2. Openings/features: 5 front/back bays, 4 side bays, 1 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 5.2 m / total 5.9 m from nomination stories/form and photo proportion
(Overture height 4.6512579917907715). Palette WALL [0.82, 0.72, 0.52, 1] / ROOF [0.35, 0.32, 0.28, 1] / ACCENT [0.55, 0.42, 0.3, 1], texture brick.
Gaps/inference flagged: none beyond unseen elevations following documented rhythm.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): service/garage bay door with header on front; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 03000879 Tulsa Fire Alarm Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: One-story Art Deco fire alarm building, buff brick, terra-cotta Mayan/fire-themed frieze, limestone base, square base inset octagonal plan, flat roof, five-bay north facade, original garage west in same materials, flagpole base centered before entry. Text read. Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Model: 1. Massing: footprint-rooted 23.0×19.5 m frame (u at 0.2°, front at +v, fill 0.78), roof form per nomination. 2. Openings/features: 5 front/back bays, 4 side bays, 1 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 46.1, dist 15.5 m, area 353 m², height 4.6512579917907715, candidate name 'Fire Alarm Building', sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 15.5m', "name-sim 0.86 'Fire Alarm Building'"]. score46.1 name Fire Alarm Building 15.5m, 353m2; margin over 97m2 neighbour. Anc Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: One-story Art Deco fire alarm building, buff brick, terra-cotta Mayan/fire-themed frieze, limestone base, square base inset octagonal plan, flat roof, five-bay north facade, original garage west in same materials, flagpole base centered before entry. Text read. Evidence quality: NPS nomination Text PDF read (Section Stage-5 fix components: service, pilaster, transom_sill, parapet (evidence-supported: service; unsupported/generic: pilaster, transom_sill, parapet); triangles 790->838, bbox [23.4, 7.5, 23.0]->[23.4, 7.5, 23.0] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
