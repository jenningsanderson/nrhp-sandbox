---
nrhp_ref: '93000741'
name: Whittier, John G., School
state: arizona
county: maricopa
city: Phoenix
address: 2004 N. 16th St.
gers_id: acbe2289-f649-4877-9e68-531d06aef809
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.04862269
lat: 33.46987461
eave_height_m: 8.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000741.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000741.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000741
sculpt: sculpt.py
anchor:
  lon: -112.04862269
  lat: 33.46987461
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000003a0000001224004922035cc0f53e9f1221bc4040b85cfdd824035cc0a240440f21bc40402fbe0dd624035cc0c8b83d9c1bbc40407143424a22035cc01cb7989f1bbc4040a7e3d64922035cc0c948ac7b1abc4040a8797d9c1f035cc0b106de7f1abc40406140e54e1f035cc046c6b4801abc40402ca0504f1f035cc0e6a3d6451bbc404080bbecd71d035cc0102384471bbc4040b55b81d71d035cc046c6b4801abc4040528b77361a035cc0580394861abc4040b1aab9371a035cc0f72235481cbc4040e20cb4f116035cc074a03d4d1cbc4040e20cb4f116035cc0e0b254281cbc40402a638dc415035cc00932022a1cbc4040e48b513214035cc0c870862c1cbc4040794b283314035cc021b64f221dbc40401a8e42ed12035cc04a35fd231dbc40406d8c9df012035cc07dd4ba6823bc4040204e16ad12035cc01294916923bc4040142d2faf12035cc00ac5b18927bc4040142d2faf12035cc06985330928bc4040eaf29ce312035cc06985330928bc404073918ce612035cc0bf5c305d2dbc40403ef1f7e612035cc036bba4202ebc40401327f73b14035cc0777c201e2ebc4040a8e6cd3c14035cc0ee64cb4d2fbc4040dd729aaa20035cc0b8ad2d3c2fbc4040a8d205ab20035cc005453d8e30bc4040fb438e0821035cc005453d8e30bc40405a63d00921035cc039aeebbc32bc40403b41518f23035cc0e6af90b932bc40403b41518f23035cc01c0b0a8332bc4040d5bac3dc24035cc05dcc858032bc40400b5b58dc24035cc088ad8f3d31bc4040b64df1b828035cc07670b03731bc4040218e1ab828035cc077be9f1a2fbc404098ef2ab528035cc03e5c72dc29bc4040949a875d25035cc0bbd97ae129bc4040d76dabb420035cc062d630e829bc4040d76dabb420035cc0a37d079a2abc4040672ecb321f035cc061bc8b9c2abc4040b5e21b0a1f035cc061bc8b9c2abc40401e56139f16035cc01af620a92abc40406c38769a16035cc0d162844b22bc4040faaaa63517035cc03ca3ad4a22bc4040304b3b3517035cc0c5ba021b21bc4040a1061dbe16035cc05a7ad91b21bc4040a1061dbe16035cc02b3ef49320bc40407bc26dc81a035cc01901158e20bc40404622d9c81a035cc0542d33b621bc404050ef98701e035cc042f053b021bc4040f0cf566f1e035cc0eac42f0620bc404091966f221f035cc0c045820420bc4040f0b5b1231f035cc036e675c421bc40402bb121ee20035cc078a7f1c121bc40401224004922035cc0b9686dbf21bc40401224004922035cc0f53e9f1221bc4040
  bbox:
  - -112.0493605
  - 33.4695582
  - -112.0480149
  - 33.4702984
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000741 — Whittier, John G., School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings),
`stage-3.gltf` (+refinement), `stage-5.gltf` (judge fix, = candidate). Status held: awaiting independent
judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

John G. Whittier School: symmetrical two-story brick, rectangular 150x60ft, hip roof rolled asphalt with gabled ventilator dormers, central frontispiece rusticated cast stone, arched entry, second-story colonnade band of five windows, tapestry brick diamond pattern, cast-stone cornice/bust tabernacles (blank trim panels). Photos 1-3 viewed.

## Match decision

Chosen GERS `acbe2289-f649-4877-9e68-531d06aef809` v2, score 110.3, dist 0.0 m,
area 5073.3 m², sources OpenStreetMap, Microsoft ML Buildings.
score 110.3 point-in/name Whittier School but 5073m2 merged campus; identity_held merged, model shrunk to documented 45.7x18.3m block in east leg toward NRHP point. Anchor = footprint ring vertex-mean (-112.048623, 33.469875),
never the NRHP point (-112.04803891299997, 33.470034300000066).

## Model / stages / palette / heights

1. Massing: explicit ranges in `sculpt.py` RANGES rooted in the footprint
   frame (u at 0°), true roof forms per range, intersecting where
   ranges meet; merged/oversize footprints shrunk as noted above.
2. Openings: flat dark strip-panels (accent [0.1, 0.14, 0.18, 1]) proud of modelled wall
   planes with pale trim backing, sub-panels ≤1.1 m, dense regular rhythm on
   primary and secondary elevations, no door/window overlap.
3. Refinement: documented porches/arcades as open colonnades, bands, steps,
   chimneys/dormers/signage only where documented (sign panels blank pale).

5. Judge fix (stage-5): brick walls encoded (WALL), projecting rusticated central frontispiece with five-window second-story colonnade, arched entry, bust tabernacle panels and diamond medallion row. Wall colour encoded via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` so the wall material carries `baseColorFactor` = WALL.

Wall [0.58, 0.34, 0.26, 1] texture `brick`, roof [0.46, 0.43, 0.4, 1], accent dark glass
only. Heights eave 8.4 m / total 11.0 m from nomination
stories/form and photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow the documented rhythm. Mapillary
not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 93000741 (Arizona tranche az8-11, Maricopa)

Independent judge (did not sculpt). Evidence: nomination Section 7/desc cache-az8-11, Photos sheets in cache-az8-11/img, renders/sheets where present, README palette/match, sculpt.py RANGES/OPENINGS/EXTRAS, candidate.gltf materials.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied for assumptive/offset/merged/complex matches.

Scores: 3.5/3.5/2.5/2/2.5 = 2.80
Verdict: HELD
Largest discrepancy: 150x60 ft brick block shrunk inside 5073 m2 merged campus; central frontispiece/five-window colonnade not distinct and brick renders pale
footprintProblem: merged

## Critique
Two-story symmetrical brick school, hip asphalt roof, ventilator dormers, regular 13-bay openings and bands. Rusticated frontispiece, bust tabernacles and tapestry-brick pattern reduced to trim bands. Wall baseColorFactor absent, brick identity lost.

## Regression / detail check
Openings in sculpt.py are regular repeated panels with consistent widths/heights and no door/window overlap in code; dark X forms in renders are panel triangulation, not irregular window shapes, so no window-regularity regression. Silhouette details checked against Section 7/photos (porch/turret/parapet/chimney/dormer/signage as applicable above); blank sign panels carry no invented lettering. No complexity added without evidence beyond the generic porch/band extras noted. Wall material in candidate.gltf has baseColorTexture with NO baseColorFactor in every tranche model, so README wall palette is not carried as a tint - scored under materials above.

## Re-judge — stage-5 (separate re-judge, az8-11)
Evidence: cache-az8-11 Section 7/desc + Photos sheets, stage-5 render vs stage-3, candidate.gltf == rounds/stage-5.gltf (hash-verified), wall baseColorFactor now encoded in stage-5 materials. Categories massing/roof, openings/bays, features, materials/color, footprint fit. Pass mean>=3.5, none<3, footprint>=3; identity caps applied.
Final scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: 150x60 ft brick block shrunk inside 5073 m2 merged campus footprint caps footprint fit
footprintProblem: merged

Stage-5: wall factor [0.58,0.34,0.26] brick encoded, projecting rusticated central frontispiece with five-window second-story colonnade, arched entry, bust tabernacle panels and diamond medallions now distinct in render. Symmetrical hip-roof massing, ventilator dormers and regular 13-bay openings retained, no regression. Merged cap drives HELD.
Regression/detail: stage-5 additions are evidence-based (no invented signage lettering; blank panels removed/medallions only where documented); window/opening panels remain regular in code/render, triangular facets are triangulation, not irregular openings; silhouette details (turret/rotunda/parapet/chimney/dormer/arcade) checked against Section 7/photos above.
