---
nrhp_ref: '79002022'
name: Busby Theatre
state: oklahoma
county: pittsburg
city: McAlester
address: Washington Ave. and 2nd St.
gers_id: 91d3385a-e8c9-46ec-b911-4bdf26462225
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: no point-in candidate; chosen 91d3385a dist
  37.1m area 490.3, 31.4x17.6m large theatre-scale footprint north of Washington/2nd
  point; far Okla Theater name candidate rejected (different theatre), smaller 287m2
  neighbour rejected on size. identity_held. Awaiting independent judge.'
lon: -95.76671423
lat: 34.93408158
eave_height_m: 13.0
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002022.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002022.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002022
sculpt: sculpt.py
anchor:
  lon: -95.76671423
  lat: 34.93408158
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009750662813f157c0aa6ba3f08f774140971fb8ca13f157c06b2c616d8c77414003835ac210f157c0cb68e4f38a7741408d1079260ff157c09736c1dc93774140eb54f99e11f157c0601dc70f9577414062f8889812f157c0694e03ab8f7741409750662813f157c0aa6ba3f08f774140
  bbox:
  - -95.766833
  - 34.933928
  - -95.7665497
  - 34.9342365
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: no point-in candidate; chosen 91d3385a
    dist 37.1m area 490.3, 31.4x17.6m large theatre-scale footprint north of Washington/2nd
    point; far Okla Theater name candidate rejected (different theatre), smaller 287m2
    neighbour rejected on size. identity_held. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002022 — Busby Theatre

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Busby Theatre: large brick structure with white trim, front organized with paired windows and heavy lintels, attic-level round-arched paired windows, large semicircular fanlight/arch over entrance (photo), stone string courses, flat/parapet roof; photo front viewed.

## Match decision

Chosen GERS `91d3385a-e8c9-46ec-b911-4bdf26462225` v1, score 2.9, dist 37.1 m,
area 490.3 m², sources ['OpenStreetMap']. no point-in candidate; chosen 91d3385a dist 37.1m area 490.3, 31.4x17.6m large theatre-scale footprint north of Washington/2nd point; far Okla Theater name candidate rejected (different theatre), smaller 287m2 neighbour rejected on size. identity_held.
Anchor = footprint ring vertex-mean (-95.76671423, 34.93408158), never the NRHP point [-95.76686078599994, 34.933629807000045].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-14.6,16.82] v[-10.65,6.96] m on footprint axes
   (u at 73.4°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.
5. Judge fix (stage 5): sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet; entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: no point-in candidate; chosen 91d3385a dist 37.1m area 490.3, 31.4x17.6m large theatre-scale footprint north of Washington/2nd point; far Okla Theater name") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 13.0 m / total 14.0 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 79002022 Busby Theatre
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: no point-in candidate; chosen 91d3385a dist 37.1m area 490.3, 31.4x17.6m large theatre-scale footprint north of Washington/2nd point; far Okla Theater name candidate rejected (different theatre), smaller 287m2 neighbour rejected on size. identity_held. Awaiting independent judge.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Busby Theatre: large brick structure with white trim, front organized with paired windows and heavy lintels, attic-level round-arched paired windows, large semicircular fanlight/arch over entrance (photo), stone string courses, flat/parapet roof; photo front viewed. Model: 1. Massing: footprint-rooted rect u[-14.6,16.82] v[-10.65,6.96] m on footprint axes (u at 73.4°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 2.9, dist 37.1 m, area 490.3 m², sources ['OpenStreetMap']. no point-in candidate; chosen 91d3385a dist 37.1m area 490.3, 31.4x17.6m large theatre-scale footprint north of Washington/2nd point; far Okla Theater name candidate rejected (different theatre), smaller 287m2 neighbour rejected on si Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: no point-in candidate; chosen 91d3385a dist 37.1m area 490.3, 31.4x17.6m large theatre-scale footprint north of Washington/2nd point; far Okla Theater name candidate rejected (different theatre), smaller 287m2 neighbour rejected on size. identity_held. Awaiting independent judge.
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet; entry transom light and continuous sill band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
