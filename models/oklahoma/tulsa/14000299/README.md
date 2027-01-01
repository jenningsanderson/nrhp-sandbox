---
nrhp_ref: '14000299'
name: McGregor House
state: oklahoma
county: tulsa
city: Tulsa
address: 1401 S. Quaker Ave.
gers_id: 1044c3be-a152-43d6-9ea6-8a21de3ba320
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.9742247
lat: 36.1423022
eave_height_m: 4.2
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000299.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000299.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000299
sculpt: sculpt.py
anchor:
  lon: -95.9742247
  lat: 36.1423022
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c5a7a55e5cfe57c03c6de8c138124240f4424b685cfe57c08b44b2913512424073b8567b58fe57c00894a87235124240565a907758fe57c00e373bad3612424038b7ae3d58fe57c0e4b78dab36124240267acf3758fe57c0903d31a138124240c5a7a55e5cfe57c03c6de8c138124240
  bbox:
  - -95.9743901
  - 36.1422561
  - -95.9741344
  - 36.1423571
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

# 14000299 — McGregor House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Ca.1920 1.5-story Prairie/Goff house, stucco, tiered flat/tapered roofs with wide boxed eaves/parapets, partial second-story penthouse set back rear (1/3 footprint), one-story full-width front porch with massive piers and varied flat/triangular arched openings (3 bays), two stucco brick chimneys, varied double-hung/casement fenestration. Text read; Photos placeholder-sized.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `1044c3be-a152-43d6-9ea6-8a21de3ba320` v2, score 90.0, dist 0.0 m,
area 240 m², height 3.158318281173706, candidate name None,
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
point-in-footprint 240m2 23x11.2m rectangular footprint.
Anchor = footprint ring vertex-mean (-95.97422470, 36.14230220), never the NRHP point
(-95.97424599999994, 36.14229300000005). Identity confidence: high (point-in-footprint/name).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.8×22.8 m frame (u at 88.9°, front at +v, fill 0.98),
   roof form per nomination.
2. Openings/features: 5 front/back bays, 6 side bays, 1 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 4.2 m / total 6.6 m from nomination stories/form and photo proportion
(Overture height 3.158318281173706). Palette WALL [0.88, 0.84, 0.76, 1] / ROOF [0.4, 0.38, 0.34, 1] / ACCENT [0.58, 0.3, 0.2, 1], texture stucco.
Gaps/inference flagged: none beyond unseen elevations following documented rhythm.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 14000299 McGregor House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Ca.1920 1.5-story Prairie/Goff house, stucco, tiered flat/tapered roofs with wide boxed eaves/parapets, partial second-story penthouse set back rear (1/3 footprint), one-story full-width front porch with massive piers and varied flat/triangular arched openings (3 bays), two stucco brick chimneys, varied double-hung/casement fenestration. Text read; Photos placeholder-sized. Evidence quality: NPS nomination Text PDF r Model: 1. Massing: footprint-rooted 10.8×22.8 m frame (u at 88.9°, front at +v, fill 0.98), roof form per nomination. 2. Openings/features: 5 front/back bays, 6 side bays, 1 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 90.0, dist 0.0 m, area 240 m², height 3.158318281173706, candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. point-in-footprint 240m2 23x11.2m rectangular footprint. Anchor = footprint ring vertex-mean (-95.97422470, 36.142302 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 9 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Ca.1920 1.5-story Prairie/Goff house, stucco, tiered flat/tapered roofs with wide boxed eaves/parapets, partial second-story penthouse set back rear (1/3 footprint), one-story full-width front porch with massive piers and varied flat/triangular arched openings (3 bays), two stucco brick chimneys, varied Stage-5 fix components: porch_gable, parapet, arches, pilaster (evidence-supported: porch_gable, parapet, arches; unsupported/generic: pilaster); triangles 772->862, bbox [26.1, 7.6, 11.9]->[26.1, 7.6, 11.9] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
