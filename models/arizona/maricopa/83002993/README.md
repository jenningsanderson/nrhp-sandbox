---
nrhp_ref: '83002993'
name: U.S. Post Office
state: arizona
county: maricopa
city: Phoenix
address: 522 N. Central Ave.
gers_id: 353e204f-5cc3-43ee-a6db-3c3642401c38
overture_version: 1
status: finished
held_reason: null
lon: -112.07445347
lat: 33.45423405
eave_height_m: 9.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002993.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002993.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002993
sculpt: sculpt.py
anchor:
  lon: -112.07445347
  lat: 33.45423405
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000001aa9520ec1045cc0fdf3d9a61dba404032eb200ac1045cc0241928df22ba404068ea758bc0045cc0fa997add22ba40408c987e2ebf045cc03c5bf6da22ba40400f1b7629bf045cc01a868f8829ba404051dcf126bf045cc0013851a62cba404022d797b6c9045cc0b46cf7bc2cba4040e0151cb9c9045cc0687ffb9529ba40405d9324bec9045cc0d048dfff22ba40402381abe1c7045cc0e88aadfb22ba404040df71e5c7045cc0746cf3b51dba40401aa9520ec1045cc0fdf3d9a61dba4040
  bbox:
  - -112.0748134
  - 33.4540299
  - -112.074167
  - 33.4544903
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002993 — U.S. Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. Two-story Mediterranean Federal Building/Post Office: main block 193x105ft, rear wing 126x60ft, brick, flat roof with sloping red mission-tile outer edge + dentiled cornice, formal north facade, public entries east/west with columned pediments, large ornamental end windows north, two rows windows, flagpole NE.

## Match decision

Chosen GERS `353e204f-5cc3-43ee-a6db-3c3642401c38` v1, score 115.0, dist 0.0 m,
area 2658.9 m², sources OpenStreetMap, USGS Lidar.
Score115 point-in-footprint, name-sim 1.00, margin 98.7; footprint T-plan matches documented main+rear wing dims.
Anchor = footprint ring vertex-mean (-112.07445347, 33.45423405), never the NRHP point
(-112.07431713099999, 33.454206172000056).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled bounds u -33.8..27.0,
   v -23.0..28.7 m, u at 0°, roof/massing per nomination.
2. Openings/features: panelized (<=1.6 m) flat dark openings with proud trim
   backing on modelled walls only, denser regular rhythm incl. secondary
   elevations, doors/porches/bays as documented.
3. Refinement: bands/cornices/parapets, chimneys seated within total height,
   dormers/balconies/columns seated, signs lettering not modelled.

Palette WALL [0.78, 0.68, 0.55, 1] / ROOF [0.55, 0.3, 0.22, 1] / ACCENT dark glass [0.15, 0.17, 0.19, 1], TEXTURE brick,
from documented materials above. Heights eave 9.6 m / total 12.4 m:
Eave 9.6/total 12.4m: two tall federal floors + tile roof edge; Overture h16 not used (includes taller elements). Gaps/inference flagged in held_reason and match decision; unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos
(or cited substitute where flagged) were sufficient for massing/openings.

## Judge reviews

# Judge review — 83002993 U.S. Post Office

Independent judge (did not sculpt), Arizona tranche az8-6 (Maricopa). Evidence: cache-az8-6 Section 7 text + photos where digitized; README identity flags govern footprint caps (assumptive/reassigned/merged/thin-margin/complex/inferred capped below pass). Front and opposite renders of candidate.gltf compared with evidence and sculpt.py palette; renderer ignores wall texture, so materials judged from palette/texture choice in sculpt.py, openings checked visible in renders.

Scores: 4/4/3.5/3.5/4.5 = 3.90
Verdict: PASS
Largest discrepancy: sloping red mission-tile roof edge reads as a raised rim around a pale flat roof, and the east/west columned entry pediments are underscaled slabs
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
T-plan footprint (score 115, point-in-footprint, name-sim 1.00) matches documented 193x105 ft main block plus 126x60 ft rear wing. Two tall floors, dentiled cornice band, arched ground / rectangular upper openings in regular bays, end entries and NE flagpole all read in both renders. Brick texture is ignored by the renderer; tan wall / red tile palette is correct in sculpt.py.

## Regression / detail check
Regression/detail: bay rhythm regular on all elevations, no overlapping-window regression; flagpole is a pole not a finial/statue, cornice and tile edge seated within total height.
