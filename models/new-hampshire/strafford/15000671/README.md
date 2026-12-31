---
nrhp_ref: 15000671
name: Somersworth High School
state: new-hampshire
county: strafford
city: Somersworth
address: 17 Grand St.
gers_id: 38b7eaa1-c225-470b-a32b-1ef985a4f4ea
overture_version: 4
status: finished
held_reason: null
lon: -70.868022875
lat: 43.262207625
eave_height_m: 12.6
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000671.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000671.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000671
sculpt: sculpt.py
anchor:
  lon: -70.868022875
  lat: 43.262207625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a94bc63192b751c00c5872158ba145402f14b01d8cb751c07976f9d687a14540c5c551b989b751c050340f6091a145408f1ce90c8cb751c03e95d39e92a14540e2900da48bb751c04fcc7a3194a14540290989b48db751c0fb3db14e95a14540c9cc052e8fb751c07b2fbe688fa145401bf33ae290b751c045ba9f5390a14540a94bc63192b751c00c5872158ba14540
  bbox:
  - -70.868298
  - 43.261958
  - -70.867781
  - 43.262369
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 6e922b28-899d-42de-af6d-4ce3d3a2c0f5
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000671 — Somersworth High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; photos viewed)

1927 Georgian Revival Hilltop/Somersworth High School, three stories, water-struck red brick with Indiana limestone/cast trim, symmetrical SE facade 15 bays wide x 3 deep, slightly projecting two-story three-bay center entrance pavilion with limestone surround/open pediment/pineapple finial/frieze, flat roof, decorative cornice + brick parapet with copper flashing, high concrete foundation, limestone lintels/sills and block pattern between 2nd/3rd floors, side entrances mid-elevation, rear gymnasium/auditorium block 8x3 bays 3 stories, coal shed + brick chimney west of gym, 1939 NW classroom addition matching materials. Site/floor plans + photos in Text PDF; Photos PDF not digitized. Tranche name misspelled 'Somoresworth'.

## Match decision

Top candidate score 90.0, dist 0.0 m (point-in-footprint), area 1013.5 m2, ML; footprint = main block (u-15..17,v-23..-4) + rear gym block + NW addition, facade axis -20 deg SE. Confident.
Chosen GERS `38b7eaa1-c225-470b-a32b-1ef985a4f4ea` v4, score 90.0, dist 0.0 m,
area 1013.5 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-70.868022875, 43.262207625), never the NRHP point
(-70.86804499999994, 43.26224200000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -20.0°),
   roof/tower/cupola massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, buttresses, chimneys, porch/steps, crosses
   as documented; lettering not modelled.

Heights eave 12.6 m / total 14.5 m. Main eave 12.6 three stories + parapet 13.4; gym/addition 11.4; total 14.5 chimney.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 15000671 Somersworth High School
Judge agent: separate judge
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Rear gym shows 6 bays vs documented 8x3 and entrance lacks open pediment/pineapple finial; add bays and finial.
footprintProblem: none
Three-storey brick main block, flat roof/parapet, projecting entrance pavilion, gym and NW addition match plan.
15-bay SE facade and 3-bay sides are regular; side entrances are present.
Limestone bands, cornice, foundation and chimney support Georgian Revival reading.
Features are simplified at pavilion crown, but massing/openings pass.
