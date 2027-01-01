---
nrhp_ref: '88001417'
name: Tipton Ridge School
state: oklahoma
county: pittsburg
city: Blocker
address: N of Blocker
gers_id: d327d846-3817-49b5-83ef-370670c5b71c
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 15.7m score 24.3 area 148.4 vs nomination
  77m2 - larger, plausibly includes NE addition/ML enlargement; no other candidate
  within 207m. identity_held. Awaiting independent judge.'
lon: -95.507517
lat: 35.12067967
eave_height_m: 3.8
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001417.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001417.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001417
sculpt: sculpt.py
anchor:
  lon: -95.507517
  lat: 35.12067967
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a967e66e7ce057c02b291ce6708f41407aa702ee79e057c04f75c8cd708f4140562d44e279e057c0c5e171f6738f414085ed27637ce057c036559c0f748f4140a967e66e7ce057c02b291ce6708f4140
  bbox:
  - -95.5075948
  - 35.12063
  - -95.5074392
  - 35.1207294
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
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest 15.7m score 24.3 area 148.4
    vs nomination 77m2 - larger, plausibly includes NE addition/ML enlargement; no
    other candidate within 207m. identity_held. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001417 — Tipton Ridge School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Tipton Ridge School: WPA one-room single-story rectangular 36x23ft cut/roughly coursed native sandstone, crude masonry incised mortar, gabled metal-sheet roof, west front door recessed behind archway with small porch, window openings with cut stone sills enclosed with wood inserts, small metal addition NE corner; photo NE view.

## Match decision

Chosen GERS `d327d846-3817-49b5-83ef-370670c5b71c` v4, score 24.3, dist 15.7 m,
area 148.4 m², sources ['Microsoft ML Buildings']. nearest 15.7m score 24.3 area 148.4 vs nomination 77m2 - larger, plausibly includes NE addition/ML enlargement; no other candidate within 207m. identity_held.
Anchor = footprint ring vertex-mean (-95.50751700, 35.12067967), never the NRHP point [-95.50740783299995, 35.12086649400004].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-6.96,6.96] v[-5.34,5.33] m on footprint axes
   (u at -1.4°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.
5. Judge fix (stage 5): documented porch/portico: paired columns, flat porch roof and entablature band at central entry; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("identity/footprint held: nearest 15.7m score 24.3 area 148.4 vs nomination 77m2 - larger, plausibly includes NE addition/ML enlargement; no other candidate within 207m. identity_he") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 3.8 m / total 6.0 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 88001417 Tipton Ridge School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 15.7m score 24.3 area 148.4 vs nomination 77m2 - larger, plausibly includes NE addition/ML enlargement; no other candidate within 207m. identity_held. Awaiting independent judge.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Tipton Ridge School: WPA one-room single-story rectangular 36x23ft cut/roughly coursed native sandstone, crude masonry incised mortar, gabled metal-sheet roof, west front door recessed behind archway with small porch, window openings with cut stone sills enclosed with wood inserts, small metal addition NE corner; photo NE view. Model: 1. Massing: footprint-rooted rect u[-6.96,6.96] v[-5.34,5.33] m on footprint axes (u at -1.4°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 24.3, dist 15.7 m, area 148.4 m², sources ['Microsoft ML Buildings']. nearest 15.7m score 24.3 area 148.4 vs nomination 77m2 - larger, plausibly includes NE addition/ML enlargement; no other candidate within 207m. identity_held. Anchor = footprint ring vertex-mean (-95.50751700, 35.12067967),  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 15.7m score 24.3 area 148.4 vs nomination 77m2 - larger, plausibly includes NE addition/ML enlargement; no other candidate within 207m. identity_held. Awaiting independent judge.
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds documented porch/portico: paired columns, flat porch roof and entablature band at central entry; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
