---
nrhp_ref: '88001412'
name: McAlester Armory
state: oklahoma
county: pittsburg
city: McAlester
address: Third and Polk Sts.
gers_id: cfe27613-308c-432d-a861-ff7f31b8a266
overture_version: 4
status: finished
held_reason: null
lon: -95.76097223
lat: 34.9432152
eave_height_m: 7.0
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001412.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001412.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001412
sculpt: sculpt.py
anchor:
  lon: -95.76097223
  lat: 34.9432152
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009c19fd68b8f057c0aaa8b008b4784140580f4efab1f057c005148f30b1784140535bea20aff057c0676e7484c2784140cd052e8fb5f057c00c03965cc57841409c19fd68b8f057c0aaa8b008b4784140
  bbox:
  - -95.7612555
  - 34.9429074
  - -95.760689
  - 34.943523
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

# 88001412 — McAlester Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

McAlester Armory: single-story rectangular 203x120ft rusticated/coursed native sandstone, high central arched/barrel roof, lower flat-roof side sections, parapets dominating roofline especially center, segmental arches above doorways and eight garage openings; photo front NE distant.

## Match decision

Chosen GERS `cfe27613-308c-432d-a861-ff7f31b8a266` v4, score 90.0, dist 0.0 m,
area 2246.1 m², sources ['Microsoft ML Buildings']. score 90.0 point-in-footprint area 2246.1 vs nomination 2263m2 - near exact.
Anchor = footprint ring vertex-mean (-95.76097223, 34.94321520), never the NRHP point [-95.76073114799999, 34.94341451100007].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-30.35,30.35] v[-18.55,18.54] m on footprint axes
   (u at 74.8°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 7.0 m / total 10.5 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 88001412 McAlester Armory
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: McAlester Armory: single-story rectangular 203x120ft rusticated/coursed native sandstone, high central arched/barrel roof, lower flat-roof side sections, parapets dominating roofline especially center, segmental arches above doorways and eight garage openings; photo front NE distant. Model: 1. Massing: footprint-rooted rect u[-30.35,30.35] v[-18.55,18.54] m on footprint axes (u at 74.8°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 2246.1 m², sources ['Microsoft ML Buildings']. score 90.0 point-in-footprint area 2246.1 vs nomination 2263m2 - near exact. Anchor = footprint ring vertex-mean (-95.76097223, 34.94321520), never the NRHP point [-95.76073114799999, 34.94341451100007]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
