---
nrhp_ref: 79000209
name: Raymond Boston and Maine Railroad Depot
state: new-hampshire
county: rockingham
city: Raymond
address: Main St.
gers_id: c5f0e501-f224-42df-8be6-50ba0aaab71e
overture_version: 4
status: finished
held_reason: null
lon: -71.1806901
lat: 43.0358819
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000209.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000209.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000209
sculpt: sculpt.py
anchor:
  lon: -71.1806901
  lat: 43.0358819
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cf3351df8dcb51c071b092ea96844540cfff06488fcb51c0f8c9ac399b8445406787aefa92cb51c04154d0a398844540331b649291cb51c04ffa8c5594844540cf3351df8dcb51c071b092ea96844540
  bbox:
  - -71.1808459
  - 43.0357768
  - -71.1805342
  - 43.0359871
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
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

# 79000209 — Raymond Boston and Maine Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1893 one-story rectangular depot: station proper with attached roofed-over areas both sides on square chamfered posts with sawn braces, central bay projections NW and SE, bow projection SW facade, clapboards to sill level and imbricated scalloped shingles above, sawn eave braces, exposed rafter tails, hip roof, brick chimney NW, semaphore SE, molded door/window heads. Photos: broad hip canopy over open platforms both long sides.

## Match decision

Chosen c5f0e501 score29.1 dist10.9m area324.3m2, nearest by wide margin; 20.5x16.3m rectangle is the canopy-roof outline converging with depot form on Main St by the tracks. Below 34: assumptive, identity_held. Rejected 59a84fab (14.4m2 shed) and 06c18252 (35.6m small building west).
Anchor = footprint ring vertex-mean (-71.1806901, 43.0358819), never the NRHP point
(-71.18082415699996, 43.03602557900007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower on footprint axes (u at 25°).
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Refinement: bands/cornices, chimneys, porches/columns, steps as documented;
   lettering not modelled.

Heights eave 3.6 m / total 6.4 m from nomination form, documented
dimensions and photo proportion. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 79000209 Raymond Boston and Maine Railroad Depot
Judge agent: 891d1276-8edf-4126-ae13-c0c7e7f6ea33 (separate judge)
Final scores: 4/3/4/3/4 = 3.6
Verdict: PASS
Largest discrepancy: Full-footprint brown platform slab and generic window/door rhythm flatten the depot; recess platform edge and differentiate ticket-bay, doors and molded heads
footprintProblem: none
Section 7/photos: one-story rectangular depot, roofed-over areas both sides on square chamfered posts with sawn braces, central bay projections NW/SE, bow projection SW, clapboard to sill and scalloped shingles above, hip roof, NW brick chimney, SE semaphore.
Broad canopy hip roof, perimeter posts, bay projections, bow, brackets, chimney and semaphore give the correct silhouette in the render.
Openings are regular generic rectangles, shingle/clapboard banding is only colour bands, and the platform slab fills the whole canopy outline.
Assumptive match scrutinised: nearest by wide margin at 10.9m and the 20.5x16.3m rectangle is the canopy outline by the tracks, so identity is plausible despite score below 34.
