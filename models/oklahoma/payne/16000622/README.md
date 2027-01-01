---
nrhp_ref: '16000622'
name: Pruett House
state: oklahoma
county: payne
city: Stillwater
address: 155 Redwood Dr.
gers_id: b2fddfbe-1989-45af-8e7b-350f00379c09
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held footprint too-small suspected,
  text-led
lon: -97.07638851
lat: 36.12006812
eave_height_m: 6.1
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000622.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000622.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000622
sculpt: sculpt.py
anchor:
  lon: -97.07638851
  lat: 36.12006812
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000da756f45e24458c0b144b126600f4240afbfdb72e44458c03a28bc5f600f4240a3b5fd86e44458c0ace9d55b5e0f4240d27eb5b4e44458c02967de605e0f4240c158dfc0e44458c04d43f9275d0f42405663096be34458c0e2d4bd045d0f424044262a65e34458c0a0cb8a975d0f4240986c3cd8e24458c0295371885d0f424074f27dcce24458c0b87deab35e0f424051ee8854e24458c094032ca85e0f4240da756f45e24458c0b144b126600f4240
  bbox:
  - -97.076462
  - 36.1200262
  - -97.0763105
  - 36.1201286
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held footprint too-small suspected,
    text-led
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000622 — Pruett House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held footprint too-small suspected, text-led. No judge scores claimed; awaiting independent judge.

## Evidence

1939 Pruett House 'The Admiral' white two-story Moderne frame, asbestos siding, very shallow-pitch asphalt roof nearly flat, ribbon corner windows both floors with continuous metal awnings upstairs, oculus over front door and in door, west front entry porch with iron-pipe column, attached two-car garage north offset west whose flat roof is railed leisure deck like cruise ship, basement areaway windows. Text read; Photos PDF not digitized, photos embedded in Text PDF.

## Match decision

Chosen GERS `b2fddfbe-1989-45af-8e7b-350f00379c09` v1, score 90.0, dist 0.0 m,
area 114.0 m², sources ['OpenStreetMap']. point-in-footprint score90 area114.0; documented 37.5ft south x 51.5ft east incl garage, footprint smaller - identity_held footprint too-small suspected.
Anchor = footprint ring vertex-mean (-97.07638851, 36.12006812), never the NRHP point
(-97.07636999999994, 36.12010600000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.5×12.3 m block on footprint axes
   (u at 12.8°, front at +v bearing 270°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 6.1 m / total 6.9 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: blank box with floating dormers/windows detached at side; footprint too-small suspected") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 16000622 Pruett House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination text/photo-only evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2.5/2/2.5/3/2 = 2.40
Verdict: HELD
Largest discrepancy: render: blank box with floating dormers/windows detached at side; footprint too-small suspected
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1939 Pruett House 'The Admiral' white two-story Moderne frame, asbestos siding, very shallow-pitch asphalt roof nearly flat, ribbon corner windows both floors with continuous metal awnings upstairs, oculus over front door and in door, west front entry porch with iron-pipe column, attached two-car garage north offset west whose flat roof is railed leisure deck like cruise ship, basement areaway windows. Text read; Pho Model: 1. Massing: footprint-rooted 15.5×12.3 m block on footprint axes (u at 12.8°, front at +v bearing 270°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 114.0 m², sources ['OpenStreetMap']. point-in-footprint score90 area114.0; documented 37.5ft south x 51.5ft east incl garage, footprint smaller - identity_held footprint too-small suspected. Anchor = footprint ring vertex-mean (-97.07638851, 36.12006812), never the NRHP  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (7 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2.5/2.5/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: render: blank box with floating dormers/windows detached at side; footprint too-small suspected
footprintProblem: too-small
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1939 Pruett House 'The Admiral' white two-story Moderne frame, asbestos siding, very shallow-pitch asphalt roof nearly flat, ribbon corner windows both floors with continuous metal awnings upstairs, oculus over front door and in door, west front entry porch with iron-pipe column, attached two-car garage north offset Stage-5 fix components: porch_gable, service, pilaster, transom_sill (evidence-supported: porch_gable, service; unsupported/generic: pilaster, transom_sill); triangles 660->710, bbox [17.8, 6.9, 16.3]->[17.8, 6.9, 16.8] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
