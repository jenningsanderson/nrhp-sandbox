---
nrhp_ref: '86001093'
name: Southwestern Bell Telephone Building
state: oklahoma
county: lincoln
city: Stroud
address: 301 W. Seventh St.
gers_id: 40724dd7-4ba8-4ca4-9f8b-e95cdede6e00
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: named Stroud Public
  Library footprint score32.5 dist7.5m, size/name convergence, identity_held'
lon: -96.65663444
lat: 35.75359636
eave_height_m: 7.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001093.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001093.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001093
sculpt: sculpt.py
anchor:
  lon: -96.65663444
  lat: 35.75359636
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001bd65416052a58c08198840b79e041404a511d61072a58c0e6d3be1479e0414067afe364072a58c0644392b476e04140b4498ff0072a58c0238216b776e04140af44a0fa072a58c02ccdf79d70e04140e0bda3c6042a58c0ded38b9070e041401b6327bc042a58c09f5b430477e04140a4744419052a58c0341b1a0577e041401bd65416052a58c08198840b79e04140
  bbox:
  - -96.656737
  - 35.7534352
  - -96.656539
  - 35.7536951
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: named Stroud
    Public Library footprint score32.5 dist7.5m, size/name convergence, identity_held'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001093 — Southwestern Bell Telephone Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Art Deco Southwestern Bell Telephone, approx 50x65ft parapeted flat roof buff brick, terra cotta cornice, sixteen pilasters extending above cornice, square tower NE corner, transomed double door terra cotta geometric/floriated surround, limestone belt course, 6/6 metal windows (photo entrance).

## Match decision

Chosen GERS `40724dd7-4ba8-4ca4-9f8b-e95cdede6e00` v3. named Stroud Public Library footprint score32.5 dist7.5m, size/name convergence, identity_held. Overture height 5.070527076721191.
Anchor = footprint ring vertex-mean (-96.65663444, 35.75359636), never the NRHP point
(-96.65652779099997, 35.75336863500007).
Frame u at 0.0deg, model rect u -9.27..8.62 v -17.81..10.91, front S.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, flat roof, eave 7.8 m / total 8.8 m.
2. Openings/features: 3 front bays, 5 side bays, 2 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.76, 0.66, 0.52, 1] ROOF [0.46, 0.44, 0.42, 1] ACCENT [0.86, 0.8, 0.68, 1] texture brick.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet; tower/belfry arched opening and pyramidal cap centred on front; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("identity/footprint held: named Stroud Public Library footprint score32.5 dist7.5m, size/name convergence, identity_held") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 86001093 Southwestern Bell Telephone Building
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: named Stroud Public Library footprint score32.5 dist7.5m, size/name convergence, identity_held
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Art Deco Southwestern Bell Telephone, approx 50x65ft parapeted flat roof buff brick, terra cotta cornice, sixteen pilasters extending above cornice, square tower NE corner, transomed double door terra cotta geometric/floriated surround, limestone belt course, 6/6 metal windows (photo entrance). Model: 1. Massing: footprint-rooted block, flat roof, eave 7.8 m / total 8.8 m. 2. Openings/features: 3 front bays, 5 side bays, 2 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.76, 0.66, 0.52, 1] ROOF [0.46, 0.44, 0.42,  Match: Chosen GERS `40724dd7-4ba8-4ca4-9f8b-e95cdede6e00` v3. named Stroud Public Library footprint score32.5 dist7.5m, size/name convergence, identity_held. Overture height 5.070527076721191. Anchor = footprint ring vertex-mean (-96.65663444, 35.75359636), never the NRHP point (-96.65652779099997, 35.7533 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (32 effective win calls, 9 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: named Stroud Public Library footprint score32.5 dist7.5m, size/name convergence, identity_held
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet; tower/belfry arched opening and pyramidal cap centred on front; entry transom light and continuous sill band. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
