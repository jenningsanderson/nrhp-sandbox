---
nrhp_ref: '98000668'
name: Norton--Johnson Buick Company
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 117-125 NW 13th St.
gers_id: 39ba4ca3-5388-4de8-b995-a73e7d1e405b
overture_version: 2
status: finished
held_reason: null
lon: -97.515098
lat: 35.4827706
eave_height_m: 13
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000668.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000668.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000668
sculpt: sculpt.py
anchor:
  lon: -97.515098
  lat: 35.4827706
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009833db15fa6058c000169e3cd1bd41403942ab38fa6058c019ff3ee3c2bd414036583849f36058c04955c9b6c2bd414095496826f36058c09bac510fd1bd41409833db15fa6058c000169e3cd1bd4140
  bbox:
  - -97.5152723
  - 35.4825047
  - -97.5148407
  - 35.4829479
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000668 — Norton--Johnson Buick Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Three-story Art Deco Norton-Johnson Buick, c.125x160 ft, buff brick with contrasting veneer/cast stone/granite, large industrial steel multipane windows with hopper panels, ground showroom/service openings, awnings, penthouse stair tower NE, one-story 1955 service wing north-west.

## Match decision

Chosen GERS `39ba4ca3-5388-4de8-b995-a73e7d1e405b` v2, score 90.0, dist 0.0 m,
area 1857.6 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Top candidate with margin; form/address converge.
Anchor = footprint ring vertex-mean (-97.51509800, 35.48277060), never the NRHP point
(-97.51505478799999, 35.48276298600007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 39.1×49.0 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 10 front bays, 8 side bays, 3 floor(s), rect openings, centred entry.
3. Refinement: documented features (cornice,awnings,sign,penthouse); sign lettering not modelled.

Heights eave 13 m / total 14.6 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 98000668 Norton--Johnson Buick Company
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Three-story Art Deco Norton-Johnson Buick, c.125x160 ft, buff brick with contrasting veneer/cast stone/granite, large industrial steel multipane windows with hopper panels, ground showroom/service openings, awnings, penthouse stair tower NE, one-story 1955 service wing north-west. Model: 1. Massing: footprint-rooted 39.1×49.0 m block (u at -180°, front at +v), roof form per nomination/photo. 2. Openings/features: 10 front bays, 8 side bays, 3 floor(s), rect openings, centred entry. 3. Refinement: documented features (cornice,awnings,sign,penthouse); sign lettering not modelled. Match: score 90.0, dist 0.0 m, area 1857.6 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Top candidate with margin; form/address converge. Anchor = footprint ring vertex-mean (-97.51509800, 35.48277060), never the NRHP point (-97.51505478799999, 35.48276298600007). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
