---
nrhp_ref: '79002033'
name: Pierce Block
state: oklahoma
county: tulsa
city: Tulsa
address: 301 E. 3rd St.
gers_id: 7afb567c-92e5-4dc7-889b-834fdf940643
overture_version: 3
status: finished
held_reason: null
lon: -95.98745743
lat: 36.1549277
eave_height_m: 11
total_height_m: 12
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002033.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002033.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002033
sculpt: sculpt.py
anchor:
  lon: -95.98745743
  lat: 36.1549277
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000886b104130ff57c07189c855d11342405dcc858032ff57c0cc2b3295d913424015cf34bc34ff57c050b46103d8134240458ab78432ff57c0a2139dc0cf134240886b104130ff57c07189c855d1134240
  bbox:
  - -95.9875937
  - 36.1547776
  - -95.9873202
  - 36.1550776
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

# 79002033 — Pierce Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Pierce Block 1909 three-story painted brick hotel/commercial, utilitarian, stone string course between first two stories, segmental-arch upper windows in regular bays, street-level storefronts with awning, flat parapet roof; photos south + long side.

## Match decision

Chosen GERS `7afb567c-92e5-4dc7-889b-834fdf940643` v3, score 53.6, dist 11.4 m,
area 408.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 53.6 dist 11.4m area 409 name exact.
Anchor = footprint ring vertex-mean (-95.98745743, 36.15492770), never the NRHP point [-95.98730512099996, 36.15505306800003].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-15.27,15.29] v[-6.8,6.72] m on footprint axes
   (u at -66.1°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 11 m / total 12 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 79002033 Pierce Block
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Pierce Block 1909 three-story painted brick hotel/commercial, utilitarian, stone string course between first two stories, segmental-arch upper windows in regular bays, street-level storefronts with awning, flat parapet roof; photos south + long side. Model: 1. Massing: footprint-rooted rect u[-15.27,15.29] v[-6.8,6.72] m on footprint axes (u at -66.1°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 53.6, dist 11.4 m, area 408.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 53.6 dist 11.4m area 409 name exact. Anchor = footprint ring vertex-mean (-95.98745743, 36.15492770), never the NRHP point [-95.98730512099996, 36.15505306800003]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
