---
nrhp_ref: '96000309'
name: Tovrea Castle
state: arizona
county: maricopa
city: Phoenix
address: 5041 E. Van Buren
gers_id: a1c837d3-d398-4ed1-85fd-094c629de1cf
overture_version: 2
status: finished
held_reason: null
lon: -111.97172996
lat: 33.44816016
eave_height_m: 11.2
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000309.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000309.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000309
sculpt: sculpt.py
anchor:
  lon: -111.97172996
  lat: 33.44816016
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e7b8646630fe5bc0dd1dbef15ab940402ff598ed2ffe5bc0900aad985bb9404082c5e1cc2ffe5bc070b77fc05eb940407c33203130fe5bc06ac6fda25fb94040520dfb3d31fe5bc05ebc1fb75fb940400ad1c6b631fe5bc03b5c06f75eb94040b7007ed731fe5bc05aaf33cf5bb940400470b37831fe5bc0b4cc22145bb94040e7b8646630fe5bc0dd1dbef15ab94040
  bbox:
  - -111.9717921
  - 33.4480879
  - -111.9716675
  - 33.4482335
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 3.5
  - 4.0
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

# 96000309 — Tovrea Castle

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1928-30 Tovrea Castle, four-story octagonal tower in stepped tiers each smaller than below, crenelated/battlement parapets, roof decks, plaster-on-wood-frame smooth walls, simple wood casement windows, granite fieldstone/river cobble terraces, copper dome with flagpole.

## Match decision

Chosen GERS `a1c837d3-d398-4ed1-85fd-094c629de1cf` v2, score 55.0, dist 62.9 m,
area 159.2 m². named Tovrea Castle footprint score 55.0 polygon-overlap; outbuildings/cottages/terraces not modelled
Anchor = footprint ring vertex-mean (-111.97172996, 33.44816016), never the NRHP point
(-111.97188905723065, 33.44879160741468). Model centre offset (0.02, 2.06) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 11.6×16.1 m main range (u at 0°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.86, 0.8, 0.68, 1] texture `stucco` (documented material colour, encoded
via `write_model(..., stage=3, texture_from_stage=3, wall_color_from_stage=3)`),
ROOF [0.36, 0.54, 0.47, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 11.2 m / total 14.6 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 96000309 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 4.5/3.5/4/4/3.5 = 3.90
Verdict: PASS
Largest discrepancy: Window count per tier is regularised/invented and terraces/cottages omitted; dome is cone rather than copper dome profile
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
Four octagonal stepped tiers, crenelated parapets, roof decks, smooth stucco plaster, copper-green dome and flagpole immediately read as Tovrea Castle. Named footprint score55 polygon-overlap; outbuildings/terraces not modelled, hence complex. Simple casements regular, no statue/spire confusion.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.
