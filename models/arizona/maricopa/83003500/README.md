---
nrhp_ref: '83003500'
name: Pieri-Elliot House
state: arizona
county: maricopa
city: Phoenix
address: 767 E. Moreland St.
gers_id: 16d4594f-255b-45b3-93ab-83ed2b40d752
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.06225057
lat: 33.46101763
eave_height_m: 6.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003500.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003500.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003500
sculpt: sculpt.py
anchor:
  lon: -112.06225057
  lat: 33.46101763
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007f8978ebfc035cc0f23f9e0205bb40407f8978ebfc035cc0598d806500bb40407fbdc282fb035cc0598d806500bb40407fbdc282fb035cc0bedc274701bb404080d767cefa035cc0bedc274701bb404080d767cefa035cc0f23f9e0205bb40407f8978ebfc035cc0f23f9e0205bb4040
  bbox:
  - -112.062312
  - 33.4609496
  - -112.062183
  - 33.4610904
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003500 — Pieri-Elliot House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

NPS Text Section 7 + Photos viewed. Two-story stucco concrete-block Prairie cubical house facing north SW corner Moreland/9th, projecting horizontal cornice moulded fascia plaster soffit spherical corner brackets, north porch offset west central round-arch opening, four jardiniere urns on square piers framing entry, porch ten-over-one + narrow four-over-one + wood glass door, three symmetric multiple-light double-hung second north centre wrought-iron balcony scrolled brackets, east bay ten-light cornice, east pairs double-hung/casements, rear south second balcony low wall jardinieres over service porch, chimney casements each level, river-cobble garage/wall rear (not modelled, flagged).

## Match decision

Chosen GERS `16d4594f-255b-45b3-93ab-83ed2b40d752` v2, score 26.1, dist 13.9 m,
area 174.6 m², sources OpenStreetMap, Microsoft ML Buildings.
Nearest <=25m assumptive score26.1 dist13.9 area175; SW-corner convergence, eastern candidate across 9th St rejected. identity_held; garage second contributing building not modelled.
Anchor = footprint ring vertex-mean (-112.06225057, 33.46101763), never the NRHP point
(-112.06204973199999, 33.46114840900003).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled bounds u -6.1..6.7,
   v -7.9..8.4 m, u at 0°, roof/massing per nomination.
2. Openings/features: panelized (<=1.6 m) flat dark openings with proud trim
   backing on modelled walls only, denser regular rhythm incl. secondary
   elevations, doors/porches/bays as documented.
3. Refinement: bands/cornices/parapets, chimneys seated within total height,
   dormers/balconies/columns seated, signs lettering not modelled.

5. Stage-5 fix: north porch recessed into cube offset west with second floor over it, round-arch front wall, rectangular side openings, square corner post, inner ten-over-one/four-over-one/door; four jardiniere urns on piers framing entry; projecting Prairie cornice enlarged with spherical corner brackets; centre balcony enlarged with brackets, trim material. Garage remains flagged unmodelled (outside modelled bounds).

Palette WALL [0.9, 0.86, 0.78, 1] / ROOF [0.55, 0.48, 0.4, 1] / ACCENT dark glass [0.17, 0.19, 0.21, 1], TEXTURE stucco,
from documented materials above. Heights eave 6.6 m / total 7.6 m:
Eave 6.6/total 7.6m two-story cubical + projecting cornice/parapet. Gaps/inference flagged in held_reason and match decision; unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos
(or cited substitute where flagged) were sufficient for massing/openings.

## Judge reviews

# Judge review — 83003500 Pieri-Elliot House

Independent judge (did not sculpt), Arizona tranche az8-6 (Maricopa). Evidence: cache-az8-6 Section 7 text + photos where digitized; README identity flags govern footprint caps (assumptive/reassigned/merged/thin-margin/complex/inferred capped below pass). Front and opposite renders of candidate.gltf compared with evidence and sculpt.py palette; renderer ignores wall texture, so materials judged from palette/texture choice in sculpt.py, openings checked visible in renders.

Scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: north porch with round-arch opening and jardiniere urns reads as a thin applied wall on a plain stucco cube; Prairie cornice and centre balcony are under-scaled, garage unmodelled
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Two-story cubical stucco mass, projecting cornice band, offset north porch arch, urn piers, east bay and rear balcony with low wall are in sculpt.py and faintly visible. Openings are sparse/large versus ten-over-one and multiple-light double-hung evidence. Assumptive nearest (score 26.1, 13.9 m, SW-corner convergence) caps footprint at 2.5; second contributing garage flagged unmodelled.

## Regression / detail check
Regression/detail: openings regular, balcony decks seated on walls, chimney seated; urn/bracket silhouette detail is token-scale.

## Re-judge (stage-5, separate re-judge, az8-6)
Evidence: cache-az8-6 Section 7/photos, front+opposite renders of candidate.gltf (= rounds/stage-5.gltf), README palette/identity flags, sculpt.py openings/palette, stage-3 regression check. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps footprint below pass as before.
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity assumptive nearest caps footprint fit; river-cobble garage remains flagged unmodelled
footprintProblem: none
Critique: North porch now recessed into the cube offset west with second floor over it, round-arch front wall, inner ten-over-one/four-over-one/door, four jardiniere urns on piers, enlarged projecting Prairie cornice with spherical corner brackets and centre balcony. Stucco cubical mass and east bay retained; openings still panelized vs multiple-light evidence. Assumptive nearest (score 26.1, 13.9 m) caps footprint at 2.5.
Regression/detail check: vs stage-3: porch/cornice/balcony enlargement is documented detail, openings regular, balcony/chimney seated; urns token-scale but present.
