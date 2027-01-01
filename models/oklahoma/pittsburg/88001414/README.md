---
nrhp_ref: '88001414'
name: New State School
state: oklahoma
county: pittsburg
city: Hartshorne
address: S of Hartshorne near North Fork Elm Creek
gers_id: 23073de0-3d01-48e5-9dab-cd500ae89b2f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.60179418
lat: 34.73046593
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001414.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001414.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001414
sculpt: sculpt.py
anchor:
  lon: -95.60179418
  lat: 34.73046593
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005798199183e657c08914b9967f5d41403ab01c2183e657c059901c9f7f5d414046e80c3183e657c0dbf236db815d414027840eba84e657c0ed0104bd815d4140b610e4a084e657c0fbbb2d477e5d4140bdbc4a8883e657c01931fd5c7e5d41405798199183e657c08914b9967f5d4140
  bbox:
  - -95.601851
  - 34.7304162
  - -95.6017535
  - 34.7305254
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001414 — New State School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

New State School: WPA one-room single-story rectangular 26x34ft rusticated/coursed native sandstone, gabled sheet-metal roof, east front sash window on cut stone sills to eaves, front door recessed behind archway, sheet-metal lean-to garage east (photo: long lean-to porch side); photo SE view.

## Match decision

Chosen GERS `23073de0-3d01-48e5-9dab-cd500ae89b2f` v4, score 34.3, dist 5.7 m,
area 90.1 m², sources ['Microsoft ML Buildings']. score 34.3 dist 5.7m area 90.1 vs nomination 82.1m2, margin 34.3.
Anchor = footprint ring vertex-mean (-95.60179418, 34.73046593), never the NRHP point [-95.60174386499995, 34.73057590500008].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-6.41,5.27] v[-4.9,3.68] m on footprint axes
   (u at -87.3°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

Heights eave 3.6 m / total 5.8 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 88001414 New State School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: New State School: WPA one-room single-story rectangular 26x34ft rusticated/coursed native sandstone, gabled sheet-metal roof, east front sash window on cut stone sills to eaves, front door recessed behind archway, sheet-metal lean-to garage east (photo: long lean-to porch side); photo SE view. Model: 1. Massing: footprint-rooted rect u[-6.41,5.27] v[-4.9,3.68] m on footprint axes (u at -87.3°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 34.3, dist 5.7 m, area 90.1 m², sources ['Microsoft ML Buildings']. score 34.3 dist 5.7m area 90.1 vs nomination 82.1m2, margin 34.3. Anchor = footprint ring vertex-mean (-95.60179418, 34.73046593), never the NRHP point [-95.60174386499995, 34.73057590500008]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; entry transom light and continuous sill band; entry steps at central door. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
