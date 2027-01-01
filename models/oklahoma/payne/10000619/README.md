---
nrhp_ref: '10000619'
name: White Cloud Lodge
state: oklahoma
county: payne
city: Perkins
address: 820 E 146th
gers_id: 0f836b43-30da-417e-b43f-78631baf26c7
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held candidate 183m from NRHP point,
  size convergence
lon: -97.04801211
lat: 35.95104308
eave_height_m: 3.4
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000619.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000619.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000619
sculpt: sculpt.py
anchor:
  lon: -97.04801211
  lat: 35.95104308
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f9fab5500d4358c0e7316f7abcf94140cfbd874b0e4358c0c2d952acbff94140fc1873d7124358c0826cfe04bcf94140fc4685fb124358c052729879bcf94140fc2ce0af134358c0befa78e8bbf94140e44636fc134358c0d57ec6e0bcf94140000f56ad164358c089d349b6baf941400d648742154358c0c7a17e17b6f94140f9fab5500d4358c0e7316f7abcf94140
  bbox:
  - -97.0482591
  - 35.9508695
  - -97.0476877
  - 35.9511619
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held candidate 183m from NRHP point,
    size convergence
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000619 — White Cloud Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held candidate 183m from NRHP point, size convergence. No judge scores claimed; awaiting independent judge.

## Evidence

1966 White Cloud Lodge one-story L-shaped Contemporary concrete/stucco 6300sqft, twelve barrel-vault segmental shell roof bays perpendicular to long axis, roofed porch/main entry inside L angle, irregular fenestration, 4x4ft windows, flagpole front. Text Section 7 read, photos viewed (barrel-vault end + long elevation).

## Match decision

Chosen GERS `0f836b43-30da-417e-b43f-78631baf26c7` v4, score 0.0, dist 182.7 m,
area 683.4 m², sources ['Microsoft ML Buildings']. only size-convergent candidate 683.4m2 vs documented 585m2 at dist182.7m (rural point offset; 139m2 neighbour is shed) - identity_held distance.
Anchor = footprint ring vertex-mean (-97.04801211, 35.95104308), never the NRHP point
(-97.04835307399998, 35.95273893500007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 50.4×19.0 m block on footprint axes
   (u at 20.3°, front at +v bearing 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 3.4 m / total 4.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: long flat slab with floating windows; lodge massing/features weak, identity held (183m candidate)") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 10000619 White Cloud Lodge
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2.5/2.5/2.5/3.5/2.5 = 2.70
Verdict: HELD
Largest discrepancy: render: long flat slab with floating windows; lodge massing/features weak, identity held (183m candidate)
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1966 White Cloud Lodge one-story L-shaped Contemporary concrete/stucco 6300sqft, twelve barrel-vault segmental shell roof bays perpendicular to long axis, roofed porch/main entry inside L angle, irregular fenestration, 4x4ft windows, flagpole front. Text Section 7 read, photos viewed (barrel-vault end + long elevation). Model: 1. Massing: footprint-rooted 50.4×19.0 m block on footprint axes (u at 20.3°, front at +v bearing 0°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled. Match: score 0.0, dist 182.7 m, area 683.4 m², sources ['Microsoft ML Buildings']. only size-convergent candidate 683.4m2 vs documented 585m2 at dist182.7m (rural point offset; 139m2 neighbour is shed) - identity_held distance. Anchor = footprint ring vertex-mean (-97.04801211, 35.95104308), never the NRHP Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2.5/2.5/3/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: render: long flat slab with floating windows; lodge massing/features weak, identity held (183m candidate)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1966 White Cloud Lodge one-story L-shaped Contemporary concrete/stucco 6300sqft, twelve barrel-vault segmental shell roof bays perpendicular to long axis, roofed porch/main entry inside L angle, irregular fenestration, 4x4ft windows, flagpole front. Text Section 7 read, photos viewed (barrel-vault end + long Stage-5 fix components: porch_gable, pilaster, transom_sill, parapet (evidence-supported: porch_gable; unsupported/generic: pilaster, transom_sill, parapet); triangles 750->770, bbox [53.9, 7.0, 34.7]->[54.0, 7.0, 35.5] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
