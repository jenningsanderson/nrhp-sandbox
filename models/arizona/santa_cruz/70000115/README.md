---
nrhp_ref: '70000115'
name: Old Tubac Schoolhouse
state: arizona
county: santa_cruz
city: Tubac
address: Address unknown at this time
gers_id: 6169d5ae-0cb1-4d8c-b9a9-6332b60c1d4a
overture_version: 2
status: finished
held_reason: null
lon: -111.04680632
lat: 31.61200304
eave_height_m: 3.6
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000115.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000115.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000115
sculpt: sculpt.py
anchor:
  lon: -111.04680632
  lat: 31.61200304
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000160000004884ebf6fec25bc09bba3ce7b89c3f4077a62b3300c35bc0c539eae8b89c3f400c66023400c35bc02fc786c9af9c3f4094a531b500c35bc02fc786c9af9c3f40296508b600c35bc03fc16ad1a79c3f40830c2e6700c35bc01542bdcfa79c3f40830c2e6700c35bc00a100533a69c3f40830c2e6700c35bc0766ad37da59c3f409bf57354ffc25bc0766ad37da59c3f40781f9100ffc25bc04ceb257ca59c3f40781f9100ffc25bc02d5679a7a79c3f405491651cfec25bc02d5679a7a79c3f40602816aefdc25bc02d5679a7a79c3f40602816aefdc25bc073e26190aa9c3f4061b5e853fdc25bc073e26190aa9c3f4061b5e853fdc25bc0674815c5ab9c3f4061b5e853fdc25bc05aaec8f9ac9c3f403dae57a2fdc25bc05aaec8f9ac9c3f403dae57a2fdc25bc0598eeb3aaf9c3f400dcbfa28fec25bc0598eeb3aaf9c3f40780b2428fec25bc09bba3ce7b89c3f404884ebf6fec25bc09bba3ce7b89c3f40
  bbox:
  - -111.0469184
  - 31.6119001
  - -111.0467119
  - 31.6121965
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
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

# 70000115 — Old Tubac Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos 1,3 viewed. Adobe 1-story roughly cruciform schoolhouse, long N-S axis ~104ft, short E-W ~63ft, pitched metal-sheet roof, double-hung windows wood trim, front (south) main entry in gable end with small arched vent above, side windows 3+ on long elevation, apartment at far (north) end, small chimney. Original 1885 one-room north portion, additions 1907/1914.

## Match decision

Chosen GERS `6169d5ae-0cb1-4d8c-b9a9-6332b60c1d4a` v2, score 115.0, dist 0.0 m,
area 458.1 m², sources OpenStreetMap, Microsoft ML Buildings. Score115.0 point-in-footprint, name-sim 1.00 'Old Tubac Schoolhouse', margin 100.7; footprint 458.1m2 cruciform outline matches documented plan (bbox 32.8x19.6m vs 104x63ft axes incl. yard walls).
Anchor = footprint ring vertex-mean (-111.04680632, 31.61200304), never the NRHP point
(-111.04675316999999, 31.612007985000048).

## Model / stages / palette / heights

1. Massing: long N-S bar + E-W cross wing, pitched metal roofs.
2. Openings/features: south gable entry + arched vent, double-hung windows on modelled long/cross walls only.
3. Refinement: chimney, entry steps, trim band.

Openings are placed only on the modelled wall segments named in `sculpt.py`
(block u[-10,21] v[-4.5,7.5] m, u at 89.9°),
not on the full footprint bounding box. Heights eave 3.6 m / total 6.5 m:
Total 6.5m matches Overture height 6.48m; eave 3.6m photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
(or the inventory form in the Photos PDF where Text is not digitized) were sufficient.

## Judge reviews

# Judge — 70000115 (independent, az2-0 Santa Cruz)

Scores: 3/3/3/4/5 = 3.60
Verdict: PASS
Largest discrepancy: intersecting cruciform roofs are too steep/bulky and the cross-wing roof dominates the shallow pitched metal roof in the photos
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination text/inventory form and NPS photos in cache-az2-0 viewed against candidate render (renders.png / render-70000115.png) and sculpt.py dimensions/openings; sculpt.py not edited.

Name-matched cruciform footprint, long bar plus cross wing, south gable entry with arched vent, regular double-hung side windows, adobe walls and grey metal roof all read correctly. Chimney rises above stated total height and apartment-end detail is thin. Detail check: windows regular, no invented dormers/signage.

Regression/detail check: window regularity, silhouette details (dome/turret/tower/finial vs spire), signage, chimneys and dormers checked against evidence as noted above; complexity without evidence counted against features.
