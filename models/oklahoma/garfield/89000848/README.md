---
nrhp_ref: '89000848'
name: Jackson School
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: 972ed5ce-4e3e-4619-a095-c01c8657dea1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held
lon: -97.828738425
lat: 36.3851627125
eave_height_m: 5.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000848.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000848.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000848
sculpt: sculpt.py
anchor:
  lon: -97.828738425
  lat: 36.3851627125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005b159799087558c013d21a834e31424066474f360a7558c04e5a5df34f314240c54ceceb0a7558c0c62066e54d31424071aab5300b7558c037c2a2224e31424035eb8cef0b7558c080d6fcf84b3142401f6d776a097558c016b6b0b849314240f00280be087558c06e3df9aa4b3142404ff11362097558c09874ef3c4c3142405b159799087558c013d21a834e314240
  bbox:
  - -97.8288535
  - 36.3850623
  - -97.8286499
  - 36.3852524
footprint_problem: none
publishable: false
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
    iteration continues; awaiting judge; identity_held
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000848 — Jackson School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Mission Revival one-story buff-brick school: central curvilinear mission parapet with cast-stone coping/quatrefoil, six-window 9/9 group, round-arch entries with red-tile shed roofs, vertical parapet elements with crosses, simulated tile roofs. Photos viewed (north facade, NW).

## Match decision

Chosen GERS `972ed5ce-4e3e-4619-a095-c01c8657dea1` v4, score 34.2, dist 5.8 m,
area 208.3 m², sources Microsoft ML Buildings. chose south candidate (208m2, score 34.2, dist 5.8m) over north neighbour: north facade fronts Illinois St so building sits south of street; identity_held.
Anchor = footprint ring vertex-mean (-97.828738425, 36.3851627125), never the NRHP point [-97.82859286199994, 36.38523242100007].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.
5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("identity/footprint held: identity_held") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 5.6 m / total 7.8 m from nomination form and photo
proportion. Wall [0.78, 0.64, 0.44, 1], roof [0.62, 0.3, 0.22, 1], accent [0.84, 0.79, 0.68, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 89000848 Jackson School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Mission Revival one-story buff-brick school: central curvilinear mission parapet with cast-stone coping/quatrefoil, six-window 9/9 group, round-arch entries with red-tile shed roofs, vertical parapet elements with crosses, simulated tile roofs. Photos viewed (north facade, NW). Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 34.2, dist 5.8 m, area 208.3 m², sources Microsoft ML Buildings. chose south candidate (208m2, score 34.2, dist 5.8m) over north neighbour: north facade fronts Illinois St so building sits south of street; identity_held. Anchor = footprint ring vertex-mean (-97.828738425, 36.3851627125), never Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (14 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds cornice/parapet cap band and raised front parapet. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
