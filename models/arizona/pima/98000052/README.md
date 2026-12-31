---
nrhp_ref: '98000052'
name: Greenway, John and Isabella, House
state: arizona
county: pima
city: Ajo
address: 1 Greenway House Dr.
gers_id: d84ab629-bd98-40dd-bcf2-71c3243bad9f
overture_version: 3
status: finished
held_reason: null
lon: -112.8699168
lat: 32.36654234
eave_height_m: 4.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000052.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000052.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000052
sculpt: sculpt.py
anchor:
  lon: -112.8699168
  lat: 32.36654234
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e9f2e670ad375cc0968b42dce62e4040624f96b5a8375cc0ec342d0cec2e404091d09673a9375cc0f1bd1afbed2e4040635232efa7375cc0b52968a4ef2e4040d982948ea8375cc0eadacd42f12e4040e2016553ae375cc06a42a4f0ea2e4040e22f7777ae375cc0f353c14deb2e404041632651af375cc0d5ca845fea2e4040c489f903af375cc0e2ee0797e92e40407c332031b0375cc065d35b4de82e40408e5c925eaf375cc02b65be28e62e40402422a1d2ad375cc0bf4c6fdae72e4040e9f2e670ad375cc0968b42dce62e4040
  bbox:
  - -112.8701289
  - 32.3663989
  - -112.8696249
  - 32.3667377
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000052 — Greenway, John and Isabella, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. 1924 Greenway House, Pueblo Revival stuccoed adobe one-story irregular horizontal massing stepped with hillside, flat roof behind parapet, tile-covered shed roofs over two front verandas on heavy timbers/log columns, 3/3 casement windows, multipane picture window master suite, elaborate bell-shaped chimney tops, attached guest quarters/garage 1925 with vigas/canales at lower level, copper-ore accent over portico.

## Match decision

score 39.9 dist 0.1m area 634.0m2, margin 20.2; diagonal footprint on hill, modelled long veranda front SE. Chosen GERS `d84ab629-bd98-40dd-bcf2-71c3243bad9f` v3, score 39.9, dist 0.1 m,
area 634.0 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean
(-112.8699168, 32.36654234), never the NRHP point (-112.86983209099998, 32.366489553000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted 40×18 m modelled block on footprint axes
   (u at 213°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

Palette wall [0.92, 0.89, 0.82, 1] / roof [0.62, 0.3, 0.17, 1] / dark-glass accent [0.08, 0.11, 0.14, 1], texture stucco.
Heights eave 4.4 m / total 5.6 m — Eave 4.4m/total 5.6m: one story stepped masses + parapet/chimneys, photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 98000052 Greenway, John and Isabella, House

Scores: 3.5/3.5/3.5/4/3.5 = 3.60
Verdict: PASS
Largest discrepancy: two front verandas merge into one long tile shed over a flat porch slab, and stepped hillside levels are only three generic masses
footprintProblem: none

## Critique
One-story Pueblo Revival stucco house, stepped horizontal masses, flat parapet roofs, tile veranda on log columns, casement/picture-window rhythm, bell-top chimneys, vigas/canales zone and copper-ore portico accent follow Section 7. Guest/garage lower level is not distinct. Palette white stucco/tile in sculpt.py.

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: veranda attached/legible, chimneys documented (bell tops), dark glass; bowties painter-sort. Flat roofs pale inset; no unevidenced dormer/signage. Double porch roof (flat slab + shed) should be simplified.
