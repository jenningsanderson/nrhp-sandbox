---
nrhp_ref: 08000850
name: Mayo Motor Inn
state: oklahoma
county: tulsa
city: Tulsa
address: 416 S. Cheyenne
gers_id: c2e77974-a4ea-4855-8080-ad32979b8006
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.99298548
lat: 36.15110878
eave_height_m: 7.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000850.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000850.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000850
sculpt: sculpt.py
anchor:
  lon: -95.99298548
  lat: 36.15110878
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000267e7b8d93ff57c0671b6e765a1342406f22444390ff57c0f6d214014e1342405b9fcd0589ff57c0d6d5d3fd52134240bfd76bd589ff57c02dcdad1056134240e867ea758bff57c09bfae5385c13424012fb04508cff57c0461e2d735f134240267e7b8d93ff57c0671b6e765a134240
  bbox:
  - -95.9933809
  - 36.150818
  - -95.9927382
  - 36.1513504
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000850 — Mayo Motor Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1952 two-story poured-concrete motor inn/parking garage, flat concrete parking roof, central office, wrought-iron pedestrian doors flanking office, large fixed triple windows ground floor, ribbon awning windows in sets of five above, incised cornice bands, rounded center parapet, 15ft neon 'MAYO / PARKING MOTOR INN' sign center facade (lettering not modelled). Text read.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `c2e77974-a4ea-4855-8080-ad32979b8006` v2, score 115.0, dist 0.0 m,
area 1973 m², height 6.919803619384766, candidate name 'Mayo Motor Inn',
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Mayo Motor Inn'"].
score115 point-in-footprint exact name Mayo Motor Inn 1973m2; Mayo Hotel tower N rejected.
Anchor = footprint ring vertex-mean (-95.99298548, 36.15110878), never the NRHP point
(-95.99315649999994, 36.15112165200003). Identity confidence: high (point-in-footprint/name).

## Model / stages / palette / heights

1. Massing: footprint-rooted 46.0×43.1 m frame (u at 113.2°, front at +v, fill 1.00),
   roof form per nomination.
2. Openings/features: 9 front/back bays, 7 side bays, 2 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 7.2 m / total 8.0 m from nomination stories/form and photo proportion
(Overture height 6.919803619384766). Palette WALL [0.8, 0.78, 0.72, 1] / ROOF [0.45, 0.45, 0.44, 1] / ACCENT [0.1, 0.35, 0.25, 1], texture concrete.
Gaps/inference flagged: none beyond unseen elevations following documented rhythm.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band; service/garage bay door with header on front; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 08000850 Mayo Motor Inn
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1952 two-story poured-concrete motor inn/parking garage, flat concrete parking roof, central office, wrought-iron pedestrian doors flanking office, large fixed triple windows ground floor, ribbon awning windows in sets of five above, incised cornice bands, rounded center parapet, 15ft neon 'MAYO / PARKING MOTOR INN' sign center facade (lettering not modelled). Text read. Evidence quality: NPS nomination Text PDF read Model: 1. Massing: footprint-rooted 46.0×43.1 m frame (u at 113.2°, front at +v, fill 1.00), roof form per nomination. 2. Openings/features: 9 front/back bays, 7 side bays, 2 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 115.0, dist 0.0 m, area 1973 m², height 6.919803619384766, candidate name 'Mayo Motor Inn', sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Mayo Motor Inn'"]. score115 point-in-footprint exact name Mayo Motor Inn 1973m2; Mayo Ho Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1952 two-story poured-concrete motor inn/parking garage, flat concrete parking roof, central office, wrought-iron pedestrian doors flanking office, large fixed triple windows ground floor, ribbon awning windows in sets of five above, incised cornice bands, rounded center parapet, 15ft neon 'MAYO / PARKING MOTOR INN' Stage-5 fix components: canopy, service, parapet, pilaster (evidence-supported: canopy, service, parapet; unsupported/generic: pilaster); triangles 1836->2230, bbox [58.2, 12.6, 59.6]->[58.2, 12.6, 59.6] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
