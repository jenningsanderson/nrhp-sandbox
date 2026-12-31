---
nrhp_ref: '79000420'
name: Shumway School
state: arizona
county: navajo
city: Shumway
address: Off AZ 77
gers_id: 43ab4e1e-1450-4a51-94a2-68e9499a76b4
overture_version: 1
status: finished
held_reason: null
lon: -110.073293
lat: 34.4065045
eave_height_m: 4.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000420.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000420.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000420
sculpt: sculpt.py
anchor:
  lon: -110.073293
  lat: 34.4065045
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000023bda8ddaf845bc0dfe2e13d0734414023bda8ddaf845bc0664aeb6f09344140284696ccb1845bc0664aeb6f09344140284696ccb1845bc0dfe2e13d0734414023bda8ddaf845bc0dfe2e13d07344140
  bbox:
  - -110.073352
  - 34.406471
  - -110.073234
  - 34.406538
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
  sculptor_agent: 11c365ba-1f7f-4cbf-bf99-28ca97ec883d
  judge_agent: 430f5dde-e041-4890-8faf-dc41155646cd
  fix_agent: 3b9ab810-c5b4-476a-8c49-27e2371aa3dc
  rejudge_agent: 1c6b8797-6d88-43b8-a0fe-fe0905cdfedf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000420 — Shumway School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

One-room brick schoolhouse 22.5x35ft, ~12ft ceiling, stone foundation, gabled cedar-shingle roof, four-gabled wood louvered belfry, 3 windows each side, 2 in front, full-width concrete steps to front door. Photo viewed.

## Match decision

Chosen GERS `43ab4e1e-1450-4a51-94a2-68e9499a76b4` v1, score 39.9, dist 0.1 m,
area 80.3 m², sources OpenStreetMap. score39.9 dist0.1m area80.3, margin 39.9; 10.8x7.4m fits 35x22.5ft.
Anchor = footprint ring vertex-mean (-110.073293, 34.4065045), never the NRHP point
(-110.07323250099995, 34.40650711200004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.8×7.4 m frame (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/sign bands as documented; lettering not modelled.

Heights eave 4.4 m / total 7.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 79000420 Shumway School

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7 / description and Photos PDF page 1 from cache-az1-3 (100012635: not digitized, README web summary only), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py and README match decision. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Note: render tool ignores wall texture, so materials scored from sculpt.py WALL/TEXTURE values. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: belfry is a plain pyramid cap instead of the four-gabled wood louvered belfry
footprintProblem: none

## Critique
One-room brick schoolhouse proportions (22.5x35 ft), gabled roof, three windows per side, two front windows flanking the door, full-width steps and stone foundation band all match text and photo. Remaining faults are minor: belfry form/louvers simplified, roof material dark rather than cedar-shingle tone, foundation clearance low. Footprint fits dims at 0.1 m.

## Regression / detail check
Windows regular and correctly counted; silhouette gable+belfry correct in outline; no chimney/signage expected.
