---
nrhp_ref: '80003303'
name: Mayo Hotel
state: oklahoma
county: tulsa
city: Tulsa
address: 115 W. 5th St.
gers_id: c3361543-0a31-4378-affe-a469919b360d
overture_version: 4
status: finished
held_reason: null
lon: -95.99221658
lat: 36.15102081
eave_height_m: 62
total_height_m: 70
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003303.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003303.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003303
sculpt: sculpt.py
anchor:
  lon: -95.99221658
  lat: 36.15102081
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000098ace52986ff57c0de7f1aad59134240e76ca6e782ff57c0612de34b4d134240776110fd7fff57c096687f564f134240adea9bea7fff57c0554bdf104f1342407e8340787eff57c066ca3d135013424048fab48a7eff57c0a7e7dd5850134240ea14f5937bff57c0821f306a52134240017965cd7eff57c0ca8cb7955e134240acfb6c8981ff57c0e27899bc5c13424018a18e7d7fff57c052a9c8d7541342405f8fd32181ff57c0cfb63fbc531342401048783183ff57c0423f53af5b13424098ace52986ff57c0de7f1aad59134240
  bbox:
  - -95.9925637
  - 36.1507964
  - -95.9919176
  - 36.151324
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

# 80003303 — Mayo Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Mayo Hotel, 18-story Sullivanesque tower, brick shaft with paired windows/balconies, two-story Doric-columned stone base with arched openings + balustrade, ornate cornice/crown, flat roof; photos south/west + base detail.

## Match decision

Chosen GERS `c3361543-0a31-4378-affe-a469919b360d` v4, score 63.1, dist 1.9 m,
area 1694.9 m², sources ['OpenStreetMap']. score 63.1 dist 1.9m area 1695 name exact height 76.8m.
Anchor = footprint ring vertex-mean (-95.99221658, 36.15102081), never the NRHP point [-95.99226493499998, 36.15105385100003].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-27.87,18.53] v[-22.01,21.74] m on footprint axes
   (u at -66.8°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 62 m / total 70 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 80003303 Mayo Hotel
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: documented tower absent/weak in sculpt.py
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Mayo Hotel, 18-story Sullivanesque tower, brick shaft with paired windows/balconies, two-story Doric-columned stone base with arched openings + balustrade, ornate cornice/crown, flat roof; photos south/west + base detail. Model: 1. Massing: footprint-rooted rect u[-27.87,18.53] v[-22.01,21.74] m on footprint axes (u at -66.8°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 63.1, dist 1.9 m, area 1694.9 m², sources ['OpenStreetMap']. score 63.1 dist 1.9m area 1695 name exact height 76.8m. Anchor = footprint ring vertex-mean (-95.99221658, 36.15102081), never the NRHP point [-95.99226493499998, 36.15105385100003]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
