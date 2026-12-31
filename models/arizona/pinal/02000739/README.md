---
nrhp_ref: 02000739
name: Templeton, Benjamin, House
state: arizona
county: pinal
city: Casa Grande
address: 923 N. Center Ave.
gers_id: 06401762-5c2d-45f4-aa83-2ac171a720ab
overture_version: 2
status: finished
held_reason: null
lon: -111.75391362
lat: 32.88252277
eave_height_m: 3.6
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000739.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000739.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000739
sculpt: sculpt.py
anchor:
  lon: -111.75391362
  lat: 32.88252277
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000154bdb0940f05bc0ec095c68f87040402b84d55842f05bc0ec095c68f87040402b84d55842f05bc0c42055b9f5704040f7459d1441f05bc0c42055b9f5704040f7459d1441f05bc04761cdb7f47040400a4d6d043df05bc04761cdb7f47040400a4d6d043df05bc052a7f22cf7704040154bdb0940f05bc052a7f22cf7704040154bdb0940f05bc0ec095c68f8704040
  bbox:
  - -111.7540495
  - 32.8824682
  - -111.7537242
  - 32.8825808
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 4.0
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

# 02000739 — Templeton, Benjamin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Benjamin Templeton House: Spanish Colonial Revival adobe, white stucco, flat parapet roof with canales and stepped corner caps, L-plan with projecting front wing, covered front porch with red-tile shed roof, low stucco wall and wood posts, chimney exterior on north side flanked by windows, rear addition nearly as large as original. Photo: white parapet mass, tile porch, chimney right.

## Match decision

Chosen GERS `06401762-5c2d-45f4-aa83-2ac171a720ab` v2, score 90.0, dist 0.0 m,
area 282.3 m², sources OpenStreetMap, Microsoft ML Buildings.
score 90.0 point-in-footprint, area 282.3m2 = original 1000-2000sqft + rear addition; margin 65.5. Polygon decomposed west block + east/rear wing.
Next candidate: 7303c7a0-dccb-4727-b832-06eec1e998e1 score 24.5 dist 15.5 m area 181.3 m².
Identity: identity confident.
Anchor = footprint ring vertex-mean (-111.75391362, 32.88252277), never the NRHP point [-111.75392479899995, 32.88254219000004].

## Model / stages / palette / heights

1. Massing: footprint decomposed into its actual rectangles/polygon on footprint
   axes (u at 0.0°), roof form per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows only on modelled walls; porches
   attached to those walls; defining porch/arch/tower/parapet features modelled legibly.
3. Refinement: parapet/coping/bands, documented chimneys only (none invented),
   brackets/canales/railings as documented; lettering not modelled.

Palette WALL [0.94, 0.91, 0.85] texture stucco, ROOF [0.62, 0.28, 0.18], ACCENT [0.16, 0.18, 0.2]
— chosen to read as the documented material, not generic tan.
Heights eave 3.6 m / total 4.8 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason, evidence and match
decision; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 02000739 (Pinal, tranche az4-0)

Judge did not sculpt this model. Evidence: nomination Section 7 and Photos PDF from cache-az4-0, candidate.gltf rendered with pipeline/render_gltf_png.py, sculpt.py palette/features checked directly (renderer may view fronts from behind and shades walls tan; that was not scored as material).

Scores: 3.5/3.5/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: L-plan projecting front wing and near-equal rear addition are merged into two overlapping rectangles, so the stepped front-plane rhythm in the photo is muted
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
White stucco adobe Spanish Colonial house: flat parapets, stepped corner caps, canales, red-tile shed entry porch with low stucco wall and wood posts, exterior north chimney flanked by windows. All are present; chimney/canales/corner caps read in render despite back-oblique view. Fenestration is generic regular casements (replacements in nomination, proportions retained) and porch extends past footprint edge. Footprint point-in-polygon, 282 m2 = original plus rear addition, identity confident. Sculpt palette white stucco/red tile checked; tan render is renderer shading.

## Regression / detail check
No stage regression; stage-3 canales/chimney/low porch wall documented. No invented signage/chimney; window regularity retained.
