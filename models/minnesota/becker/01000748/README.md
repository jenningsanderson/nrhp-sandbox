---
nrhp_ref: 01000748
name: Holmes Block
state: minnesota
county: becker
city: Detroit Lakes
address: 710-718 Washington Ave.
gers_id: bad8e896-1d66-4980-a912-3f1765e28c35
gers_ids:
- bad8e896-1d66-4980-a912-3f1765e28c35
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held: duplicate merged Block 6 GERS shared with Graystone'
lon: -95.84593242
lat: 46.81904193
eave_height_m: 8.0
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000748.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000748.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000748
sculpt: sculpt.py
anchor:
  lon: -95.84593242
  lat: 46.81904193
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000006a32e36d25f657c0f9b1930bdf684740adeea2f92df657c094a46b26df684740bf428b112ef657c0d272a087da684740e5a0df5229f657c0d8497d59da684740329a4b6029f657c026d98fb9d768474087bb1f5c26f657c0cda7339cd76847402ea1cc5026f657c09cd5a7c1d968474005847b0a25f657c0e49b12b5d9684740c3d9081f25f657c0399270c6d5684740c6c03a8e1ff657c0da2d138fd56847404f8d3cb51ff657c0fc1c1f2dce6847404d648b4924f657c061866b5ace6847402f1dce5724f657c0f1d6f9b7cb684740467efd101bf657c027d64e39cb68474075d487e41af657c0344b02d4d4684740746cf3b51df657c01a2bd615d868474044e5ba841ef657c08066101fd8684740cd83aa871ef657c0a3c629dfd86847406a32e36d25f657c0f9b1930bdf684740
  bbox:
  - -95.8465618
  - 46.8187019
  - -95.8453914
  - 46.81931
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held: duplicate merged Block 6 GERS shared
    with Graystone'
  sculptor_agent: f4d63f2a-eea4-493c-8fe5-2e360e4a614f
  judge_agent: 7690414c-0d8b-467c-9ab7-2d4ad208e22a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000748 — Holmes Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1892 two-story Holmes Building + 1900 Teague Addition, red-brick east/north fronts, cream-brick rear/south, raised-brick cornice with corbeling, brick pilasters, large 2nd-story windows (now halved with wood panels above), stone lintels/sills, chamfered NE corner with arched 'Holmes Block' tablet, east storefronts with flat awning, north medium windows + sloped awnings, Teague 25ft east front/135ft south side with stone name/date band, south 1/1 windows/storefronts. East front total 105ft, south 135ft match footprint edges. Photo viewed.

## Match decision

Chosen shared GERS score 90.0 point-in-footprint, dist 0.0m, area 2463.6m2. DUPLICATE GERS with Graystone Hotel 99000774: footprint merges whole Block 6; Holmes modelled as east/south sub-polygon (east 32m, south 43m edges match documented 105/135ft), Graystone as north/west sub-polygon. identity_held: subdivision line inferred.
Anchor = footprint ring vertex-mean (-95.84593242, 46.81904193), never the NRHP point [-95.84554375699997, 46.81892936100007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 47.5x48.9 m frame (u at 0°), roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/canopy/steps, dormers/gablets as documented; lettering/signage text not modelled.

Heights eave 8.0 m / total 8.7 m from story count, nomination dimensions and photo proportion.
Palette wall [0.52, 0.28, 0.22, 1] roof [0.3, 0.28, 0.28, 1] accent [0.82, 0.76, 0.64, 1] texture brick, from documented materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 01000748 Holmes Block

Independent critical judge (separate from sculptor). Compared candidate/stage renders and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn10. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3.0/2.5/2.5/3.0/2.0 = 2.6
Verdict: HELD
Largest discrepancy: north-front windows are placed on the inferred internal subdivision line shared with the Graystone, while the actual diagonal highway front is largely blank except the tablet arch
footprintProblem: one-of-several

Massing/roof: two-story flat-parapet east/south sub-polygon; east front ~32 m and south side ~43 m match documented 105/135 ft for Holmes+Teague, but the block shape is an inferred slice of the merged Block 6 footprint. Openings/bays: east 11 upper windows/storefronts and south rhythm are regular, yet halved upper windows with wood panels above, brick pilasters and stone lintels are absent, and the north row is on an internal line. Features: east awning, cornice, chamfer tablet and Teague band present; north sloped awnings absent, tablet lettering not modelled. Materials/color: red brick fronts right, but cream-brick south/rear and painted/panelled lower levels are not differentiated. Footprint fit: duplicate GERS shared with 99000774, subdivision inferred.

Regression/detail check: Stage-3 cornice/awning/tablet add no irregular openings; silhouette is correctly parapeted with no dormers/chimneys, but regularity on the internal north line is itself the defect.
