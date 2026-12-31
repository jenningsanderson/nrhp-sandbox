---
nrhp_ref: '84002988'
name: Cimarron County Courthouse
state: oklahoma
county: cimarron
city: Boise City
address: Cimarron Ave.
gers_id: 8691ed8a-b8fc-492e-bcd3-abce296c490c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -102.51315497
lat: 36.72968468
eave_height_m: 10.8
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002988.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002988.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002988
sculpt: sculpt.py
anchor:
  lon: -102.51315497
  lat: 36.72968468
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000046feaa6dd4a059c0a76329ed685d4240a82105aadaa059c05f6facd5685d42406c6578a2daa059c003c1d2af635d424040e2b265d4a059c0df7426c8635d424046feaa6dd4a059c0a76329ed685d4240
  bbox:
  - -102.5133462
  - 36.7296047
  - -102.5129637
  - 36.7297646
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002988 — Cimarron County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): monumental proud four-column Ionic portico with wider frieze/name inset, enlarged balconies/escutcheon/banisters, legible cornice+palisade, regular end/long-wall bays all floors incl. west arched entry; addressing judge largest discrepancy (portico orientation/scale, blank west/half wall).
Status held: awaiting independent judge; stage-5 fix candidate awaiting re-judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1926 three-story red-brick neoclassical courthouse, approx. square in text, lower level patterned brick with concrete water table, four large Ionic columns rising two stories to frieze with stone inset 'Cimarron County Courthouse', third-story windows between columns with small metal-railed balconies, plain cornice and low brick palisade with carved stone escutcheon, front concrete stairs with brick banisters, arched doorway. Photo 1 (view from west) viewed.

## Match decision

Chosen GERS `8691ed8a-b8fc-492e-bcd3-abce296c490c` v2, score 130.0, dist 0.0 m,
area 589.6 m², sources OpenStreetMap, Microsoft ML Buildings. score 130.0 point-in-footprint, name-sim 1.00, margin 130 over far neighbours; 34.0x17.4m rectangle. Identity certain; long axis modelled as front (south) facade, caption/orientation discrepancy flagged.
Anchor = footprint ring vertex-mean (-102.51315497, 36.72968468), never the NRHP point
(-102.51301302399997, 36.72972301000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.5°),
   roof/tower/dome massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, columns/porch/marquee/signage/chimneys as
   documented; lettering not modelled.

Heights eave 10.8 m / total 11.7 m from nomination storeys and
photo proportion (see sculpt.py SPEC note). Palette wall [0.55, 0.28, 0.22],
roof [0.35, 0.33, 0.32], accent [0.16, 0.18, 0.22], texture brick.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 84002988 Cimarron County Courthouse

Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: portico orientation/scale: four two-story Ionic columns, frieze, balconies and palisade/escutcheon are recessed/miniature on the long facade, while the west photo front and half the long wall read blank
footprintProblem: none

Independent judge (separate from sculptor), cache-ok1-0. Compared candidate.gltf render
(render-judge-84002988.png in cache) against cached NPS nomination Section 7 text and
Photos sheet. Score order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Materials scored
from documented palette/texture in sculpt.py/README where the render washes wall
texture to tan.

Three-story block and red-brick palette are right and identity is certain (point-in-footprint, name match), but the 34.0x17.4 m slab contradicts the approximately square nomination plan in effect, the roof is a plain dark slab with no legible cornice/palisade, and window bays cluster on one half instead of a regular courthouse rhythm. Regression/detail: windows are regular where present, but the escutcheon is a speck, balconies/stone inset/brick banisters are not legible, and no signage substitute reads at model scale.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: portico/balconies now legible but sit on the long facade of a 34.0x17.4 m slab, while photo/text front is the approx.-square west front; roof remains a plain dark slab
footprintProblem: none
Re-judge (separate): stage-5 render vs cached NPS photo/Section 7 (cache-ok1-0). Regular bays now span the facade, columns/stairs/balconies/palisade added. Regression vs stage-3: no invented ornament; window rhythm regular, escutcheon still a speck, no signage lettering invented.
