---
nrhp_ref: '82003692'
name: Heierding Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 35 Harrison Ave.
gers_id: c448820c-73f9-49a0-b268-be4f27785be1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.51099156
lat: 35.47271306
eave_height_m: 8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003692.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003692.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003692
sculpt: sculpt.py
anchor:
  lon: -97.51099156
  lat: 35.47271306
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d4168d6bb26058c0cffcc5c782bc4140a24f9abcb76058c0db34b6d782bc41407f0cc281b56058c042b0aa5e7ebc414075e04158b26058c034dcdb8882bc4140d4168d6bb26058c0cffcc5c782bc4140
  bbox:
  - -97.5112144
  - 35.4726065
  - -97.5108853
  - 35.472743
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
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

# 82003692 — Heierding Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story-plus-basement red-brick triangle, Harrison frontage c.74 ft, 5th St 97 ft, third side 61 ft, streets meet at 40 degrees, entrance at wedge point; lavish white stone ornament dividing sections, outlining upper windows, herringbone decorative panels, stone cornices.

## Match decision

Chosen GERS `c448820c-73f9-49a0-b268-be4f27785be1` v2, score 37.6, dist 2.4 m,
area 230.8 m², candidate name 'Randall Elliot Associates Architects', sources ['OpenStreetMap'].
Top candidate with margin; form/address converge.
Anchor = footprint ring vertex-mean (-97.51099156, 35.47271306), never the NRHP point
(-97.51114106899996, 35.47263520100006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.8×22.6 m block (u at -45°, front at +v), roof form per nomination/photo.
2. Openings/features: 3 front bays, 3 side bays, 2 floor(s), rect openings, centred entry.
3. Refinement: documented features (cornice,prism,sign); sign lettering not modelled.

Heights eave 8 m / total 8.8 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: roof geometry broken/warped over facade; massing needs rework") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003692 Heierding Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2.5/3/3/3.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: render: roof geometry broken/warped over facade; massing needs rework
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-story-plus-basement red-brick triangle, Harrison frontage c.74 ft, 5th St 97 ft, third side 61 ft, streets meet at 40 degrees, entrance at wedge point; lavish white stone ornament dividing sections, outlining upper windows, herringbone decorative panels, stone cornices. Model: 1. Massing: footprint-rooted 21.8×22.6 m block (u at -45°, front at +v), roof form per nomination/photo. 2. Openings/features: 3 front bays, 3 side bays, 2 floor(s), rect openings, centred entry. 3. Refinement: documented features (cornice,prism,sign); sign lettering not modelled. Match: score 37.6, dist 2.4 m, area 230.8 m², candidate name 'Randall Elliot Associates Architects', sources ['OpenStreetMap']. Top candidate with margin; form/address converge. Anchor = footprint ring vertex-mean (-97.51099156, 35.47271306), never the NRHP point (-97.51114106899996, 35.47263520100006). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (8 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2.5/3/3/3.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: render: roof geometry broken/warped over facade; massing needs rework
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Two-story-plus-basement red-brick triangle, Harrison frontage c.74 ft, 5th St 97 ft, third side 61 ft, streets meet at 40 degrees, entrance at wedge point; lavish white stone ornament dividing sections, outlining upper windows, herringbone decorative panels, stone Stage-5 fix components: pilaster, transom_sill, parapet (evidence-supported: none; unsupported/generic: pilaster, transom_sill, parapet); triangles 476->490, bbox [31.6, 9.3, 31.6]->[31.6, 9.3, 31.6] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
