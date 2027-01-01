---
nrhp_ref: '04000122'
name: Ottawa County Courthouse
state: oklahoma
county: ottawa
city: Miami
address: 102 East Central
gers_id: e7a80f27-3f39-4cf7-81d9-aff7e736b2e0
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held low score/margin, rejected southern footprint
  as jail/annex; awaiting independent judge
lon: -94.875661
lat: 36.874418
eave_height_m: 12.6
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000122.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000122.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000122
sculpt: sculpt.py
anchor:
  lon: -94.875661
  lat: 36.874418
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000020be028706b857c0481f4ebbf36f42406f6d97ec0eb857c0bf9767caf36f4240ecea9ff10eb857c0575bb1bfec6f4240eee2a2ff0ab857c0b15efbb8ec6f4240a10040040bb857c043d59e48e66f42401ab9139106b857c007191241e66f424020be028706b857c0481f4ebbf36f4240
  bbox:
  - -94.875912
  - 36.874214
  - -94.875398
  - 36.874627
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; identity_held low score/margin, rejected southern footprint
    as jail/annex; awaiting independent judge
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000122 — Ottawa County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos 1-2 viewed: four-story Moderne courthouse 1952-54 wrapping 1916 building; concrete first floor, three white-brick floors above, flat roofs, setback smaller fourth floor, pilasters separating vertically aligned metal 4/5-pane hopper windows, projected concrete entrances with flat roofs, bas-relief panels above first-floor windows N/W/S, south half-circle projection flanked by square towers, one-story square corner sections, concrete copings/dripstone, roof antenna and mechanical box, east fire escape (simplified).

## Match decision

Chosen GERS `e7a80f27-3f39-4cf7-81d9-aff7e736b2e0` v1, score 14.3, dist 25.7 m,
area 1609 m², sources OpenStreetMap, evidence [].
identity_held: chosen OSM footprint score 14.3 dist 25.7m area 1609.3m2 just south of Central Ave at 102 E Central (45.7x45.5m L-plan); rejected southern ML footprint 27.0m/1764.3m2 as jail/annex south of courthouse per Section 7. Margin 1.3 only - size/address convergence, flagged. Anchor = footprint ring vertex-mean (-94.875661, 36.874418), never the NRHP point
(-94.87593564799994, 36.87411998400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-22.4,23.3]
   v[-22.4,23.1], u at -0.2°,
   eave 12.6 m / total 14.6 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.84, 0.82, 0.78, 1] roof [0.42, 0.42, 0.42, 1] accent [0.35, 0.36, 0.38, 1],
   texture brick.

Gaps/inference: identity_held low score/margin, rejected southern footprint as jail/annex; awaiting independent judge. Unseen elevations follow documented rhythm.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: low score/margin, rejected southern footprint as jail/annex") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 04000122 Ottawa County Courthouse
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: low score/margin, rejected southern footprint as jail/annex
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos 1-2 viewed: four-story Moderne courthouse 1952-54 wrapping 1916 building; concrete first floor, three white-brick floors above, flat roofs, setback smaller fourth floor, pilasters separating vertically aligned metal 4/5-pane hopper windows, projected concrete entrances with flat roofs, bas-relief panels above first-floor windows N/W/S, south half-circle projection flanked by square towers, one-stor Model: 1. Massing: footprint-rooted rect u[-22.4,23.3] v[-22.4,23.1], u at -0.2°, eave 12.6 m / total 14.6 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering  Match: score 14.3, dist 25.7 m, area 1609 m², sources OpenStreetMap, evidence []. identity_held: chosen OSM footprint score 14.3 dist 25.7m area 1609.3m2 just south of Central Ave at 102 E Central (45.7x45.5m L-plan); rejected southern ML footprint 27.0m/1764.3m2 as jail/annex south of courthouse per Secti Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 11 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: low score/margin, rejected southern footprint as jail/annex
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
