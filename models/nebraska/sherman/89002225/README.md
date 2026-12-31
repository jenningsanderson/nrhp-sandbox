---
nrhp_ref: '89002225'
name: Sherman County Courthouse
state: nebraska
county: sherman
city: Loup City
address: 630 O St.
gers_id: fb66084a-1b19-41aa-bd44-98c2fd12636f
overture_version: 2
status: finished
held_reason: null
lon: -98.96657935
lat: 41.27525101
eave_height_m: 9.6
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002225.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002225.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002225
sculpt: sculpt.py
anchor:
  lon: -98.96657935
  lat: 41.27525101
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001db924bddebd58c0393b63a93fa3444076d377c8debd58c077233d563aa3444024ad4214ddbd58c0a7a7d94d3aa344404d2cf015ddbd58c07d42d19739a34440609d19b3dbbd58c0d7451b9139a34440017ed7b1dbbd58c077f52a323aa344408a39083adabd58c03c399e2a3aa3444067bf492edabd58c01bc693933fa344401db924bddebd58c0393b63a93fa34440
  bbox:
  - -98.9667226
  - 41.2751943
  - -98.9664417
  - 41.2753803
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 27192706-1b02-41a3-a18a-6f9c2ca7877e
  judge_agent: cefcbb11-543d-42ab-805c-49ebe6b5e895
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89002225 — Sherman County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1920-21 Beaux Arts County Citadel courthouse, 60x74ft, two stories on raised basement, flat roof, rectangular, centered south entrance pavilion, secondary west/north entries; pilasters separate two bays either side of main entrance, east/west facades five bays; white terra-cotta trim: decorative courses, water table, pilasters, second-story continuous sills, coping/parapet panels, entry pavilion, round-arched first-floor window surrounds with foliated/Adamesque ornament; red/tan brick walls; Gettysburg Address inscription over entrance (lettering not modeled); globe lights on terra-cotta pedestals flanking entry steps. Photo 1 (S+E facades) viewed.

## Match decision

Chosen GERS `fb66084a-1b19-41aa-bd44-98c2fd12636f` v2, score 115.0, dist 0.0 m,
area 439.6 m², sources OpenStreetMap, Microsoft ML Buildings. score 115.0 point-in-footprint + exact name match, area 439.6m2; outline main block 23.3x18.1m plus centered south entry tab vs documented 22.6x18.3m. Margin 115.
Anchor = footprint ring vertex-mean (-98.96657935, 41.27525101), never the NRHP point
(-98.96645503199994, 41.27524739000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.0°,
   model rect u -11.7..11.6, v -3.9..14.2 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Palette wall [0.6, 0.42, 0.32, 1], roof [0.4, 0.39, 0.37, 1], accent [0.24, 0.26, 0.3, 1], texture brick.
Heights eave 9.6 m / total 10.3 m. Eave 9.6m/total 10.3m parapet from raised basement+two stories/photo; Overture height 7.84m low.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 89002225 Sherman County Courthouse

Scores: 4/3.5/3.5/4/4.5 = 3.9
Verdict: PASS
Largest discrepancy: Second-story windows are single wide openings rather than the documented narrow paired recessed windows, and pilasters are modeled only on the south front rather than between bays and at corners on all facades.
footprintProblem: none

Independent judge (did not sculpt). Evidence: nomination Section 7 and Photo 1 (south/east facades) in cache-ne1-2; render of candidate.gltf.

Critique: Massing/roof 4 — rectangular two stories on raised basement, flat roof/parapet and centered south entry pavilion match the County Citadel description and photo. Openings/bays 3.5 — two bays either side of the south entrance, five-bay east/west/north rhythms, round-arched first-floor windows and large arched pavilion window are present; pairing of upper windows and basement windows are missing, and west/north secondary doors overlap the regular bay rhythm. Features 3.5 — terra-cotta bands/water table/coping, pavilion, inscription slab (lettering not modeled) and globe-light pedestals are indicated; fluted paired columns, mutules and foliated/Adamesque surrounds are simplified. Materials/color 4 — red/tan brick with white terra-cotta trim is the documented contrast. Footprint fit 4.5 — score 115 with exact name match, main block plus south entry tab close to documented 60x74 ft.

Regression/detail check: Bays are regular with no invented dormers/chimneys/statue; silhouette correctly stays a flat parapet block with entry pavilion. Globe discs on short columns are a crude but evidence-based detail, not a regression.
