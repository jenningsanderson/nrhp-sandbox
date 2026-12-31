---
nrhp_ref: '94001412'
name: Newton County Courthouse
state: arkansas
county: newton
city: Jasper
address: Courthouse Sq.
gers_id: 8e04f1db-1911-4466-bd61-29486dd0e7b8
overture_version: 3
status: finished
held_reason: null
lon: -93.1868993
lat: 36.0080548
eave_height_m: 8.0
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001412.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001412.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001412
sculpt: sculpt.py
anchor:
  lon: -93.1868993
  lat: 36.0080548
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000100000000cc28135f34b57c026a94c3107014240be94cb90f44b57c0bee5a03a0c014240ffc5d8aef54b57c0a18a76700b01424094409479f54b57c06ced7daa0a0142405206b3aef64b57c0425a63d009014240d50f45dcf74b57c06dc5a3f9080142409998d30af84b57c09c2f9ba50901424021a7542ef94b57c0015768d6080142400494e1d3f74b57c0b71380da03014240a6ed04a0f64b57c0756671b504014240c390e6d9f64b57c0217c838a0501424040e0dcbaf64b57c03ff152a00501424071e07ab9f44b57c0d37cdf0907014240cab5b28ef44b57c0c16d1228070142405f306e59f44b57c02090f062060142400cc28135f34b57c026a94c3107014240
  bbox:
  - -93.1870838
  - 36.0079301
  - -93.1867193
  - 36.0081857
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001412 — Newton County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos in Text PDF viewed where present; Photos PDF returned a placeholder image, not digitized separately)

1939 WPA two-storey reinforced-concrete and limestone courthouse, restrained Art Deco, native Ozark stone, H-shaped symmetrical plan, flat built-up tar roof, concrete foundation sheathed in limestone, no chimneys (flues). North/front: two projecting wings flanking central connector, double-leaf entrance under concrete 'Newton County' sign panel with Art Deco bands (lettering not modelled), pilaster pairs with decorative concrete caps, WPA plaque, single window above entrance, window bay each side each floor plus smaller stair window, wings lit by single window each floor. South similar with two single-leaf entrances and three windows each floor in connector. East/west: three full-height pilasters, four window bays. Metal hopper windows. Section 7 text read; Photos PDF placeholder.

## Match decision

Chosen score 108.3 point-in-footprint with name 'Newton County District Court', area 435 m2, margin 93.5. H-plan footprint modelled as polygon prism; window segments approximated on rotated H outline, flagged.
Chosen GERS `8e04f1db-1911-4466-bd61-29486dd0e7b8` v3, score 108.3, dist 0.0 m,
area 435 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-93.1868993, 36.0080548), never the NRHP point
(-93.18703750799995, 36.00806404100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.8×28.3 m frame (u at 0.0°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign panel as documented; lettering not modelled.

Heights eave 8.0 m / total 8.5 m. Eave 8.0 m/total 8.5 m parapet from two-storey form; Overture height 7.58 m corroborates eave order.
Gaps/inference flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
for a held candidate, with gaps flagged rather than filled from imagery.

## Judge reviews

# Judge - newton/94001412

Scores: 4/3/3/4/5 = 3.8
Verdict: PASS
Largest discrepancy: window placement approximated on diagonal segments across the rotated H-plan - some windows sit off the true wing/connector walls in render, and the 'Newton County' sign panel reads as a roof box (lettering not modelled)
footprintProblem: none

Massing/roof: H-shaped symmetrical plan extruded as footprint prism with flat roof/parapet - correct WPA courthouse form. Openings: front double-leaf entrance, window above, bays each side/floor, south two entrances and connector windows, four bays E/W approximated. Features: sign panel, pilaster pairs with caps and steps present; Art Deco banding/WPA plaque simplified. Materials: native Ozark limestone texture, flat built-up roof. Footprint: point-in-footprint with name convergence, 435 m2, margin 93.5 - excellent. Regression/detail: window grid regular, no chimneys invented (flues only, correct), no dormers.

Evidence: nomination Section 7 text and photos in Text PDF from sculptor cache cache-scott-newton (Photos PDFs are placeholders, not digitized separately); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with README evidence summary. Pass bar: mean>=3.5, none<3, footprint>=3. Independent judge, did not sculpt; sculpt.py not edited.
