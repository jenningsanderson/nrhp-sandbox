---
nrhp_ref: '87000736'
name: Hooker Town House
state: arizona
county: cochise
city: Willcox
address: 235 E. Stewart
gers_id: 2b97b84a-62c7-47fe-856e-42fef80e8125
overture_version: 2
status: finished
held_reason: null
lon: -109.8402655
lat: 32.25284693
eave_height_m: 3.7
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000736.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000736.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000736
sculpt: sculpt.py
anchor:
  lon: -109.8402655
  lat: 32.25284693
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000004def8744c6755bc08869dfdc5f2040406a8c310bc8755bc0b1e88cde5f2040406ad14c41c8755bc046a863df5f204040c9f08e42c8755bc0c56526625b2040405e262fd7c7755bc031a64f615b204040f3e505d8c7755bc05083b3a5582040403596b036c6755bc0bbc3dca458204040d6766e35c6755bc0a11342075d2040409514b3b9c5755bc0a11342075d204040cab447b9c5755bc0945f50f05e204040184ff344c6755bc0291f27f15e2040404def8744c6755bc08869dfdc5f204040
  bbox:
  - -109.8403479
  - 32.2527052
  - -109.8401931
  - 32.2529258
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000736 — Hooker Town House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Ca.1900 Queen Anne adobe town house, 1 story, documented 40x40ft, stucco sheathing, central panel door with transom, platform veranda with open rail/plain wood posts/shed roof wrapping front, hip roof in sketch/photo, small chimneys visible in photo. Inventory form + photo in Photos PDF (Text not digitized).

## Match decision

Chosen GERS `2b97b84a-62c7-47fe-856e-42fef80e8125` v2, score 35.1, dist 4.9 m,
area 281.4 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Score 35.1 dist 4.9m area 281.4m2; footprint 24.4x14.6m includes veranda/outbuilding, modelled 13x13m main block + veranda within footprint.
Anchor = footprint ring vertex-mean (-109.84026550, 32.25284693), never the NRHP point
(-109.84032609499997, 32.25297011600003).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 13.0×13.0 m on footprint axes
   (u at -90.1°, offset (3.5,-0.5) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

Heights eave 3.7 m / total 6.0 m from nomination form and photo proportion.
Wall [0.9, 0.85, 0.75, 1], roof [0.5, 0.46, 0.42, 1], accent [0.42, 0.36, 0.3, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 87000736 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: openings are sparse and veranda rail/posts are simplified versus inventory photo
footprintProblem: none

## Critique
1-storey 40x40 ft stucco/adobe house modelled as 13x13m main block within footprint that includes veranda/outbuilding; hip roof, wraparound platform veranda with posts/shed roofs and small chimneys match evidence (text not digitized, inventory photo used). Central door/transom rhythm could be clearer.

## Regression/detail check
Chimneys and veranda silhouette documented, windows regular; no dormers/signage invented.
