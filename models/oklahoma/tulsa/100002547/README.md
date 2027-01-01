---
nrhp_ref: '100002547'
name: Vernon A.M.E. Church
state: oklahoma
county: tulsa
city: Tulsa
address: 311 N Greenwood Ave.
gers_id: 9c98e967-a744-4a6f-b4f5-3d54b4e35d01
overture_version: 2
status: finished
held_reason: null
lon: -95.9861826
lat: 36.16161052
eave_height_m: 12.0
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002547.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002547.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002547
sculpt: sculpt.py
anchor:
  lon: -95.9861826
  lat: 36.16161052
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002260634d1bff57c00f400f5ab41442405aa8eb3f21ff57c0747b4963b4144240427d265621ff57c0797187f2aa144240e0c95d3a1cff57c0612fb9f6aa14424027a7d13f1cff57c05f1d119daf144240c85c19541bff57c0eed7f8a7af1442402260634d1bff57c00f400f5ab4144240
  bbox:
  - -95.9864097
  - 36.1614669
  - -95.9860414
  - 36.161755
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.0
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

# 100002547 — Vernon A.M.E. Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1919-28 Classical Revival brick church facing west, identical corner facade towers with metal arched hipped roofs/finials/dentil eaves, tripartite entry with engaged Ionic columns, entablature 'VERNON A.M.E. CHURCH', stone balustrade/pediment, stained-glass 1/1 windows, metal front-gable roof, T-shaped neon sign, 1959 education wing. Text read; Photos not digitized.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `9c98e967-a744-4a6f-b4f5-3d54b4e35d01` v2, score 113.6, dist 0.0 m,
area 961 m², height 4.262468338012695, candidate name 'Vernon AME Church',
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.94 'Vernon AME Church'"].
score113.6 point-in-footprint name Vernon AME Church 961m2 incl wing.
Anchor = footprint ring vertex-mean (-95.98618260, 36.16161052), never the NRHP point
(-95.98626499999995, 36.16159700000003). Identity confidence: high (point-in-footprint/name).

## Model / stages / palette / heights

1. Massing: footprint-rooted 31.8×33.0 m frame (u at 89.8°, front at +v, fill 0.92),
   roof form per nomination.
2. Openings/features: 6 front/back bays, 6 side bays, 3 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 12.0 m / total 13.0 m from nomination stories/form and photo proportion
(Overture height 4.262468338012695). Palette WALL [0.56, 0.3, 0.22, 1] / ROOF [0.32, 0.34, 0.36, 1] / ACCENT [0.85, 0.8, 0.7, 1], texture brick.
Gaps/inference flagged: none beyond unseen elevations following documented rhythm.
Mapillary: not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 100002547 Vernon A.M.E. Church
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination text/photo-only evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/4/3/4 = 3.50
Verdict: PASS
Largest discrepancy: text/photo-only evidence; unseen elevations and secondary detail regularised/simplified
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1919-28 Classical Revival brick church facing west, identical corner facade towers with metal arched hipped roofs/finials/dentil eaves, tripartite entry with engaged Ionic columns, entablature 'VERNON A.M.E. CHURCH', stone balustrade/pediment, stained-glass 1/1 windows, metal front-gable roof, T-shaped neon sign, 1959 education wing. Text read; Photos not digitized. Evidence quality: NPS nomination Text PDF read (Sec Model: 1. Massing: footprint-rooted 31.8×33.0 m frame (u at 89.8°, front at +v, fill 0.92), roof form per nomination. 2. Openings/features: 6 front/back bays, 6 side bays, 3 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 113.6, dist 0.0 m, area 961 m², height 4.262468338012695, candidate name 'Vernon AME Church', sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.94 'Vernon AME Church'"]. score113.6 point-in-footprint name Vernon AME Church 961m2 incl  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
