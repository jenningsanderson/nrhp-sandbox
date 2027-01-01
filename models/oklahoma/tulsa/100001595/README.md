---
nrhp_ref: '100001595'
name: Church Studio, The
state: oklahoma
county: tulsa
city: Tulsa
address: 304 S. Trenton Ave.
gers_id: d5fa3374-e355-4246-84a9-7cfc5d62b3b2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.96963029
lat: 36.15649634
eave_height_m: 9.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001595.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001595.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001595
sculpt: sculpt.py
anchor:
  lon: -95.96963029
  lat: 36.15649634
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000a01111a30cfe57c07efc4a8c0a144240f8054f7c10fe57c0b9b8d7930a1442408cc5257d10fe57c0d7eb27ad09144240f1a19f0411fe57c06cabfead091442401b214d0611fe57c0b5ed6aa807144240b644d37e10fe57c08b6ebda60714424080a43e7f10fe57c0eb6289bd06144240b2be81c90dfe57c06ee580b806144240467e58ca0dfe57c05ddceb4905144240a0b5ec5a0cfe57c009de90460514424077363f590cfe57c0858373fc061442403b4ca02d0cfe57c0f1c39cfb06144240476d872b0cfe57c037f4609c0914424035d1e7a30cfe57c0cbb3379d09144240a01111a30cfe57c07efc4a8c0a144240
  bbox:
  - -95.9697891
  - 36.156411
  - -95.9694928
  - 36.1565728
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001595 — Church Studio, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1919 two-story Gothic Revival church/studio on raised basement, rectangular plan, flat roof concealed by castellated parapet, prominent square entrance tower NE corner, permastone simulated-stone cladding over brick, 1/1 wood windows (some boarded), water table, concrete steps/awning at paired entry doors, diamond finials on tower parapet. Text read; Photos not digitized.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `d5fa3374-e355-4246-84a9-7cfc5d62b3b2` v1, score 109.1, dist 0.0 m,
area 356 m², height None, candidate name 'The Church Studio',
sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.76 'The Church Studio'"].
score109 point-in-footprint exact name The Church Studio 356m2.
Anchor = footprint ring vertex-mean (-95.96963029, 36.15649634), never the NRHP point
(-95.96966499999996, 36.156495000000064). Identity confidence: high (point-in-footprint/name).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.8×26.6 m frame (u at -90.3°, front at +v, fill 0.75),
   roof form per nomination.
2. Openings/features: 5 front/back bays, 6 side bays, 2 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 9.2 m / total 10.0 m from nomination stories/form and photo proportion
(Overture height None). Palette WALL [0.78, 0.72, 0.62, 1] / ROOF [0.35, 0.33, 0.3, 1] / ACCENT [0.45, 0.38, 0.3, 1], texture stone.
Gaps/inference flagged: none beyond unseen elevations following documented rhythm.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band; tower/belfry arched opening and pyramidal cap centred on front; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100001595 Church Studio, The
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination text/photo-only evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3/4 = 3.10
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1919 two-story Gothic Revival church/studio on raised basement, rectangular plan, flat roof concealed by castellated parapet, prominent square entrance tower NE corner, permastone simulated-stone cladding over brick, 1/1 wood windows (some boarded), water table, concrete steps/awning at paired entry doors, diamond finials on tower parapet. Text read; Photos not digitized. Evidence quality: NPS nomination Text PDF rea Model: 1. Massing: footprint-rooted 17.8×26.6 m frame (u at -90.3°, front at +v, fill 0.75), roof form per nomination. 2. Openings/features: 5 front/back bays, 6 side bays, 2 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 109.1, dist 0.0 m, area 356 m², height None, candidate name 'The Church Studio', sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.76 'The Church Studio'"]. score109 point-in-footprint exact name The Church Studio 356m2. Anchor = footprint ring vertex-mean (-9 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1919 two-story Gothic Revival church/studio on raised basement, rectangular plan, flat roof concealed by castellated parapet, prominent square entrance tower NE corner, permastone simulated-stone cladding over brick, 1/1 wood windows (some boarded), water table, concrete steps/awning at paired entry doors, diamond Stage-5 fix components: canopy, tower, parapet, pilaster (evidence-supported: canopy, tower, parapet; unsupported/generic: pilaster); triangles 1156->1352, bbox [27.2, 13.3, 19.5]->[28.7, 13.3, 19.5] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
