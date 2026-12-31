---
nrhp_ref: '83001404'
name: Rhodes Pharmacy
state: delaware
county: new_castle
city: Newark
address: 36 E. Main St.
gers_id: 421a0d8e-4a42-4678-8d14-db53b7b85989
overture_version: 1
status: finished
lon: -75.75166305
lat: 39.683423866666665
eave_height_m: 8.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001404.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001404.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001404
anchor:
  lon: -75.75166305
  lat: 39.683423866666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002d509ced1bf052c0ae6cd5647cd743402d3993db1bf052c0a9f7544e7bd743401c5b74571bf052c0b28aeda474d743402e8782be19f052c065eda5df74d74340d5809c8b1af052c03c35f2d47ed74340631e43111cf052c03cd9cd8c7ed743402d509ced1bf052c0ae6cd5647cd74340
  bbox:
  - -75.7517131
  - 39.6832472
  - -75.7515713
  - 39.6835581
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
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

# 83001404 — Rhodes Pharmacy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Text N-5606: 'two-story, brick commercial building with a concrete Gothic Revival facade... three bays by three-sided pilasters... pointed arch defines each bay... trifoliated-arch galleries... parapet... gargoyles'. Photo p.1 confirms white facade, arches, galleries.

## Match decision

Top candidate point-in-footprint; neighbouring storefront footprint rejected. South narrow end = facade.
Chosen GERS 421a0d8e-4a42-4678-8d14-db53b7b85989 v1, score 90.0, dist 0.0 m,
area 282.2 m2, Overture height None, sources ['OpenStreetMap'],
name None, evidence ['point-in-footprint', 'dist 0.0m'].
NRHP point [-75.75167978599995, 39.683425612000065] (never the anchor).
Anchor = footprint ring vertex-mean (-75.75166305, 39.683423866666665), unverified.
No Mapillary used; NPS text/photos sufficient.

## Model / stages / heights

8.4x33.8 m brick block, white Gothic concrete south facade, 3 pointed arches, gallery bands, pilaster parapet.
1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/pilasters/chimneys/dormers as documented; lettering not modelled.

Heights: eave 8.6 m, total 9.2 m. Two-story commercial block: parapet 8.6 m, pilaster extensions 9.2 m from Photo p.1 proportions and 31 ft lot frontage; no Overture height.
Uncertainties: Side/rear openings inferred (party walls); removed battlements/turrets not restored; lettering/sign not modelled.

## Judge reviews

# Judge — 83001404 Rhodes Pharmacy (NJ23, separate critical judge)

Final scores: 3.5/3.5/3.0/3.5/4.0 = 3.5
Verdict: PASS
Largest discrepancy: Gothic facade detail is blocky — trifoliated galleries are plain trim blocks and the canine gargoyles are accent boxes, with arches reading as solid dark openings.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Narrow-end two-story block (8.4x33.8 m), flat roof behind parapet, square three-bay facade with three-sided pilasters and parapet extensions, three pointed-arch first-floor bays (centre doorway, flanking storefronts) and three narrow second-floor windows per bay match Text/Photo p.1; gallery bands above and below the windows are present. Side/rear sash are inferred and sparse against party walls. Materials: WALL palette [0.55,0.32,0.26] brick texture (embedded texture mean RGB 135,77,65; wall has baseColorTexture, no baseColorFactor — renderer pale side walls disregarded) for the brick block, trim baseColorFactor [0.88,0.83,0.72] as the whitewashed concrete facade (slightly cream vs photo white), roof [0.35,0.34,0.33], accent [0.14,0.16,0.20].
Identity: Confirmed — point-in-footprint at 36 E. Main St., narrow facade to street, Gothic Revival concrete front is unmistakable. Bay/window regularity on the facade is correct; no regression.
