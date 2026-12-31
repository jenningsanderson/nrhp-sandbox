---
nrhp_ref: '89000168'
name: El Zaribah Shrine Auditorium
state: arizona
county: maricopa
city: Phoenix
address: 1502 W. Washington St.
gers_id: acfec9a8-612c-4f8b-a47c-2aa87bf5ebd7
overture_version: 3
status: finished
held_reason: null
lon: -112.0918113
lat: 33.44856454
eave_height_m: 9.5
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000168.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000168.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000168
sculpt: sculpt.py
anchor:
  lon: -112.0918113
  lat: 33.44856454
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e921646adc055cc00917f2086eb94040a89dabf7e5055cc00917f2086eb94040a89dabf7e5055cc0f0abcd5a65b94040e921646adc055cc0f0abcd5a65b94040e921646adc055cc00917f2086eb94040
  bbox:
  - -112.0921611
  - 33.4484056
  - -112.0915781
  - 33.4486705
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.0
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

# 89000168 — El Zaribah Shrine Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings),
`stage-3.gltf` (+refinement, = candidate). Status held: awaiting independent
judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

El Zaribah Shrine Auditorium: two-story rectangular Moorish Revival brick/stucco prism, flat rolled-asphalt roof behind parapet with inverted-arch cornice, pointed-arch south loggia/entrances, double-hung windows, western stage/fly-tower section, blank sign panel above south arches (lettering not modelled). Photos 1-3 viewed.

## Match decision

Chosen GERS `acfec9a8-612c-4f8b-a47c-2aa87bf5ebd7` v3, score 39.2, dist 0.8 m,
area 1585.7 m², sources OpenStreetMap, Microsoft ML Buildings.
score 39.2, dist 0.8m, named Arizona Mining and Mineral Museum (successor use); identity confident. Anchor = footprint ring vertex-mean (-112.091811, 33.448565),
never the NRHP point (-112.09156928799996, 33.44855377500005).

## Model / stages / palette / heights

1. Massing: explicit ranges in `sculpt.py` RANGES rooted in the footprint
   frame (u at 0°), true roof forms per range, intersecting where
   ranges meet; merged/oversize footprints shrunk as noted above.
2. Openings: flat dark strip-panels (accent [0.1, 0.14, 0.18, 1]) proud of modelled wall
   planes with pale trim backing, sub-panels ≤1.1 m, dense regular rhythm on
   primary and secondary elevations, no door/window overlap.
3. Refinement: documented porches/arcades as open colonnades, bands, steps,
   chimneys/dormers/signage only where documented (sign panels blank pale).

Wall [0.9, 0.84, 0.74, 1] texture `stucco`, roof [0.45, 0.42, 0.38, 1], accent dark glass
only. Heights eave 9.5 m / total 11.0 m from nomination
stories/form and photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow the documented rhythm. Mapillary
not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 89000168 (Arizona tranche az8-11, Maricopa)

Independent judge (did not sculpt). Evidence: nomination Section 7/desc cache-az8-11, Photos sheets in cache-az8-11/img, renders/sheets where present, README palette/match, sculpt.py RANGES/OPENINGS/EXTRAS, candidate.gltf materials.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied for assumptive/offset/merged/complex matches.

Scores: 4/3.5/3/3/4 = 3.50
Verdict: PASS
Largest discrepancy: pointed-arch south loggia is flat arch panels and inverted-arch cornice is only a band, but massing/footprint are correct
footprintProblem: none

## Critique
Two-story Moorish Revival rectangular prism, flat rolled-asphalt roof, taller western stage/fly section, blank sign panel. Render matches flat two-height massing; south arch/rect openings regular. Wall baseColorFactor absent (texture only) but pale stucco result is close; grey roof present. Pass at bar, features are weakest category.

## Regression / detail check
Openings in sculpt.py are regular repeated panels with consistent widths/heights and no door/window overlap in code; dark X forms in renders are panel triangulation, not irregular window shapes, so no window-regularity regression. Silhouette details checked against Section 7/photos (porch/turret/parapet/chimney/dormer/signage as applicable above); blank sign panels carry no invented lettering. No complexity added without evidence beyond the generic porch/band extras noted. Wall material in candidate.gltf has baseColorTexture with NO baseColorFactor in every tranche model, so README wall palette is not carried as a tint - scored under materials above.
