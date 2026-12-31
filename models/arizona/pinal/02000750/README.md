---
nrhp_ref: '02000750'
name: Church of the Nazarene
state: arizona
county: pinal
city: Casa Grande
address: 305 E. Fourth St.
gers_id: fdf193e9-d533-494f-8d6b-112dcffdd4a3
overture_version: 1
status: finished
held_reason: null
lon: -111.75063718
lat: 32.87739841
eave_height_m: 5.4
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000750.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000750.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000750
sculpt: sculpt.py
anchor:
  lon: -111.75063718
  lat: 32.87739841
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000049be124809f05bc07d2079e75070404071c1be420bf05bc06490bb085370404059d5dc1b0df05bc0197be5304e70404036d71f170bf05bc0a450bb044c704040181d35cb0af05bc06ead8acb4c7040400d8cbcac09f05bc07a47d7964b704040b418e19208f05bc0ae96e0794e704040baa46abb09f05bc09cf7a4b84f70404049be124809f05bc07d2079e750704040
  bbox:
  - -111.7508001
  - 32.8773068
  - -111.7505233
  - 32.877534
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.1
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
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

# 02000750 — Church of the Nazarene

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Church of the Nazarene: Mission Revival concrete block white stucco, front-gabled nave with parapet, projecting entry vestibule echoing gable at lower height, stylized curvilinear/stepping parapet, large arched segmented transom over entry doors flanked by small rectangular windows, pilasters suggesting buttresses framing entry and dividing five-bay sides, arched recesses with windows, raised entry platform with low stucco sidewalls. Photo: white stepped gable front, arched entry.

## Match decision

Chosen GERS `fdf193e9-d533-494f-8d6b-112dcffdd4a3` v1, score 90.0, dist 0.0 m,
area 351.9 m², sources OpenStreetMap, USGS Lidar.
score 90.0 point-in-footprint, area 351.9m2; margin 70.8. Polygon decomposed nave + projecting vestibule.
Next candidate: f0b77c93-0520-450c-890f-560c3c437793 score 19.2 dist 20.8 m area 111.5 m².
Identity: identity confident.
Anchor = footprint ring vertex-mean (-111.75063718, 32.87739841), never the NRHP point [-111.75067521099999, 32.877510321000045].

## Model / stages / palette / heights

1. Massing: footprint decomposed into its actual rectangles/polygon on footprint
   axes (u at 57.2°), roof form per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows only on modelled walls; porches
   attached to those walls; defining porch/arch/tower/parapet features modelled legibly.
3. Refinement: parapet/coping/bands, documented chimneys only (none invented),
   brackets/canales/railings as documented; lettering not modelled.

Palette WALL [0.94, 0.91, 0.86] texture stucco, ROOF [0.38, 0.34, 0.3], ACCENT [0.15, 0.17, 0.2]
— chosen to read as the documented material, not generic tan.
Heights eave 5.4 m / total 7.9 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason, evidence and match
decision; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 02000750 (Pinal, tranche az4-0)

Judge did not sculpt this model. Evidence: nomination Section 7 and Photos PDF from cache-az4-0, candidate.gltf rendered with pipeline/render_gltf_png.py, sculpt.py palette/features checked directly (renderer may view fronts from behind and shades walls tan; that was not scored as material).

Scores: 4/4/4/4/4.5 = 4.10
Verdict: PASS
Largest discrepancy: projecting entry vestibule is wider than in the photo and glass-block windows in the entry pilasters plus basement side windows are missing
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Mission Revival white-stucco church: front-gabled nave with parapet, lower projecting vestibule echoing gable, stylized curvilinear/stepping parapet, large arched segmented transom over double doors flanked by small rectangular windows, buttress pilasters dividing five-bay sides, arched side windows, raised platform with low sidewalls. Model captures all major elements, five arched windows per side and pilasters; stepped parapet read is boxy but legible. Footprint point-in-polygon 351.9 m2, identity confident. Palette white stucco checked; renderer views front from behind/side so transom is partly occluded.

## Regression / detail check
No regression; stage-3 stepped parapet/pilasters/platform documented. Windows regular; signage correctly omitted, no chimney invented.
