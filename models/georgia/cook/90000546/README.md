---
nrhp_ref: '90000546'
name: SOWEGA Building
state: georgia
county: cook
city: Adel
address: 100 S. Hutchinson Ave.
gers_id: 6f72df29-5720-48f9-a36f-12e6ac7edbf6
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -83.42346322
lat: 31.13680414
eave_height_m: 11.2
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000546.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000546.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000546
sculpt: sculpt.py
anchor:
  lon: -83.42346322
  lat: 31.13680414
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000ced1996a1cdb54c0dc8882740c233f40f89b9a151bdb54c0d1257733fe223f4005227a0819db54c0477eb38300233f406b323e2718db54c0dc7f098101233f40a070766b19db54c0ab9c514e0f233f40ced1996a1cdb54c0dc8882740c233f40
  bbox:
  - -83.4236094
  - 31.1366913
  - -83.4233492
  - 31.1369523
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: f06ec53f-1097-44e6-ad82-463ea9ae87f6
  judge_agent: 3c130870-5ee9-442d-a481-1cfcd2a11bce
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000546 — SOWEGA Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`,
`rounds/stage-5.gltf` (= candidate, fix round after judge).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1930 SOWEGA Building: three-story red brick Commercial Style, roof deck, buff terra-cotta beltcourse/window trim/parapet cups/quoins, light marble base, terra-cotta tracery under cornice and false-balcony balustrade, green terra-cotta watermelons in lozenges between 2nd/3rd floors, three ground commercial bays + foyer/elevator lobby, metal awning. Photos 1-2 viewed.

## Match decision

Score90 point-in-footprint area447.0, margin54.5 over adjacent 471m2 candidate. Chosen GERS `6f72df29-5720-48f9-a36f-12e6ac7edbf6` v1, score 90.0,
dist 0.0 m, area 447.0 m², sources ['OpenStreetMap'].
Anchor = footprint ring vertex-mean (-83.42346322, 31.13680414), never the NRHP point
(-83.42350045199998, 31.136751204000063).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) (-12, 12, -8.5, 8.5) (u0,u1,v0,v1) on footprint axes
   (u at -72.1°, front at +v inferred), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, cupola/tower/sign
   bands as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): ground floor rebuilt as three wide commercial bays plus foyer/elevator door with buff piers and metal awning; green terra-cotta watermelon lozenges (green accent) in buff lozenge discs between 2nd/3rd floors, false-balcony balustrade, stacked quoins, parapet cups and cornice tracery discs.
   Regression check vs stage-3: no added complexity without evidence;
   unchanged massing/palette except as stated in this stage-5 note.

Heights eave 11.2 m / total 12.0 m from nomination form and
photo proportion. Palette wall [0.5, 0.26, 0.2, 1] roof [0.3, 0.3, 0.32, 1] accent [0.82, 0.76, 0.62, 1],
texture brick. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS evidence
used as labelled above (text-only where photos not digitized).

## Judge reviews

# Judge review — georgia/cook/90000546

Independent judge agent: 3c130870-5ee9-442d-a481-1cfcd2a11bce (separate from sculptor f06ec53f-1097-44e6-ad82-463ea9ae87f6). LOCAL ONLY.
Method: read nomination Section 7/description and photos from cache-ga5 (text-only where Photos PDF not digitized), rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: ground floor is largely blank instead of three commercial bays plus foyer/elevator lobby, and the signature green terra-cotta watermelon lozenges, tracery, false-balcony balustrade and quoins are absent
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: Section 7 + photos 1-2 viewed. Three-story red-brick Commercial Style block with regular upper bays and flat roof deck in kind, but parapet cups/cornice tracery, buff terra-cotta beltcourse/window trim, light marble base and metal awning (thin slab only) are not readable; roof cap renders as tan shallow pyramid. Palette in spec (red brick/buff) plausible. Footprint score 90, point-in-footprint, 447.0 m2. Regression/detail: upper windows regular, ground-floor rhythm missing; no watermelon silhouette detail.

## Re-judge (stage 5, rj-ga5)
Independent re-judge agent: e2087cff-72cf-4041-b3e2-b403065d3ca4 (separate from sculptor f06ec53f-1097-44e6-ad82-463ea9ae87f6 and first judge 3c130870-5ee9-442d-a481-1cfcd2a11bce). LOCAL ONLY.
Method: read nomination Section 7/description and photos from cache-ga5 (text-only where Photos PDF not digitized), viewed stage5-renders/contact.png and per-ref stage-5 render vs nomination photo, verified candidate.gltf hash equals rounds/stage-5.gltf and differs from stage-3. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: tan shallow-pyramid roof cap and floating dark awning slab contradict the flat parapeted Commercial Style block; green terra-cotta watermelon lozenges/tracery read as green window panels rather than ornament between floors
footprintProblem: none

Section 7 + photos 1-2: three-story brick block, regular upper bays, ground commercial bays/foyer, quoins and parapet detail improved over stage 3. Buff terra-cotta trim/beltcourse, false-balcony balustrade and marble base remain weak. Red-brick/buff palette plausible in spec. Regression/detail: upper windows regular; lozenge detail present in kind but not legible as watermelon ornament.
