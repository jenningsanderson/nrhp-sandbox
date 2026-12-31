---
nrhp_ref: 78000210
name: Cheshire County Courthouse
state: new-hampshire
county: cheshire
city: Keene
address: 12 Court St.
gers_id: 6a3f0007-99da-4062-a557-898a0c5f7206
overture_version: 2
status: finished
lon: -72.279665736
lat: 42.934436418
eave_height_m: 9.0
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000210.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000210.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000210
sculpt: sculpt.py
anchor:
  lon: -72.279665736
  lat: 42.934436418
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000007a50f5d0e31152c01ac231cb9e774540116d6c1beb1152c0d9aac9f89c774540f913950deb1152c021e7fd7f9c7745402f41fcb2ea1152c08229b97999774540ed3a657fea1152c0b2857bc097774540af21382ee31152c0b1db6795997745408cec9458e31152c0b1a71dfe9a774540212235ede21152c04b9af5189b7745407a53910ae31152c04bdc74159c7745407a81a32ee31152c0fd80ac4c9d7745408c48b9a0e31152c0390f27309d7745407a50f5d0e31152c01ac231cb9e774540
  bbox:
  - -72.2799748
  - 42.9343186
  - -72.2794755
  - 42.9345335
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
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

# 78000210 — Cheshire County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1858-59 two-story brick courthouse, rusticated granite foundation, round-headed windows, three-bay east front with arcaded central entry porch on brick pillars/pilasters, granite belt course, pilastered second story with corbelling, slate hip roof bracketed cornice, decorative gable wall dormer on front slope, octagonal louvered belfry gilded roof weathervane; 1911-12 rear vault extension. Photo p1 (belfry) viewed; text+photos.

## Match decision

CONFIDENT: top candidate score 139.5 dist 0.0m point-in-footprint, OSM name 'Cheshire County Court House' name-sim 0.98, 666.3m2. Next candidates are the separate county courthouse/hall buildings west, rejected by name/dist. Chosen GERS `6a3f0007-99da-4062-a557-898a0c5f7206` v2, score 139.5,
dist 0.0 m, area 666.3 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-72.279665736, 42.934436418), never the NRHP point
(-72.27954189599996, 42.934434708000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/roof and documented wings/extensions
   (u axis 7.2°; see sculpt.py `massing()`).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos
   (`openings()`).
3. Refinement: bands/cornices, chimneys, porch/tower/bays, steps as documented
   (`refinement()`); lettering not modelled.

Heights eave 9.0 m / total 19.0 m from nomination
form/dimensions and photo proportion. Unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 78000210 Cheshire County Courthouse
Judge agent: separate judge 081919be-7838-4171-9346-30474e2cf715
Final scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: Lighten granite foundation/belt detailing and make belfry roof read gilded; foundation accent is too dark.
footprintProblem: none
Two-storey brick block, three-bay east front with arcaded entry porch, round-headed windows, pilastered second storey, bracketed cornice, front gable dormer and rear vault extension all match Section 7/photo.
Side six-bay arched rhythm is regular; hip roof is somewhat shallow and belfry small relative to photo.
Octagonal louvered belfry with vane is present; gilded roof is only cream trim.
Point-in-footprint named match and model fills outline well; brick palette right, granite foundation too dark.
