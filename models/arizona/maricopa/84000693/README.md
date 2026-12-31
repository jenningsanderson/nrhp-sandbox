---
nrhp_ref: '84000693'
name: Elliott House
state: arizona
county: maricopa
city: Tempe
address: 1010 Maple Ave.
gers_id: 984a6c95-3082-49cd-a159-b79ede7d5edc
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.9409822
lat: 33.4183516
eave_height_m: 3.6
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000693.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000693.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000693
sculpt: sculpt.py
anchor:
  lon: -111.9409822
  lat: 33.4183516
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007dcc07043afc5bc04031b2648eb540407dcc07043afc5bc07effe6c589b540402bc0779b37fc5bc07effe6c589b540402bc0779b37fc5bc04031b2648eb540407dcc07043afc5bc04031b2648eb54040
  bbox:
  - -111.941041
  - 33.418267
  - -111.940894
  - 33.418408
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000693 — Elliott House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

Inventory form in Photos PDF Section 7 + inset photo (Text not digitized). One-story wood-frame clapboard bungalow, shingled medium-pitched central + porch roofs gables fronting, intersecting perpendicular medium-pitched roof, open bracketed gable eaves lattice vents peaks, short south extension medium roof bracketed gable, low rear addition low-pitched open eaves clapboard, front porch single central entry ten-light sidelights, porch roof two short tapering pillars on tall square concrete piers, two low piers two-step entry concrete porch, double-hung discrete, side entry stoop, clapboard garage rear (not modelled).

## Match decision

Chosen GERS `984a6c95-3082-49cd-a159-b79ede7d5edc` v1, score 29.5, dist 10.5 m,
area 212.9 m², sources OpenStreetMap, USGS Lidar.
Nearest <=25m assumptive score29.5 dist10.5 area213 bungalow convergence. identity_held; garage flagged unmodelled.
Anchor = footprint ring vertex-mean (-111.94098220, 33.41835160), never the NRHP point
(-111.94115422399994, 33.418309574000034).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled bounds u -5.9..8.6,
   v -9.8..6.6 m, u at 0°, roof/massing per nomination.
2. Openings/features: panelized (<=1.6 m) flat dark openings with proud trim
   backing on modelled walls only, denser regular rhythm incl. secondary
   elevations, doors/porches/bays as documented.
3. Refinement: bands/cornices/parapets, chimneys seated within total height,
   dormers/balconies/columns seated, signs lettering not modelled.

5. Stage-5 fix: medium-pitched roofs lowered (total 6.4 -> 5.5 m, README/SPEC updated); central gable over house only, porch gable separated below it, perpendicular roof lowered — gables no longer collide over entry; entry with distinct ten-light sidelights; lattice vent in central gable peak; chimney within new total.

Palette WALL [0.86, 0.82, 0.72, 1] / ROOF [0.42, 0.36, 0.3, 1] / ACCENT dark glass [0.17, 0.19, 0.21, 1], TEXTURE clapboard,
from documented materials above. Heights eave 3.6 m / total 5.5 m:
Eave 3.6/total 5.5m one-story bungalow + intersecting gables. Gaps/inference flagged in held_reason and match decision; unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos
(or cited substitute where flagged) were sufficient for massing/openings.

## Judge reviews

# Judge review — 84000693 Elliott House

Independent judge (did not sculpt), Arizona tranche az8-6 (Maricopa). Evidence: cache-az8-6 Section 7 text + photos where digitized; README identity flags govern footprint caps (assumptive/reassigned/merged/thin-margin/complex/inferred capped below pass). Front and opposite renders of candidate.gltf compared with evidence and sculpt.py palette; renderer ignores wall texture, so materials judged from palette/texture choice in sculpt.py, openings checked visible in renders.

Scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: intersecting central, perpendicular and porch gables collide and obscure the central porch entry; roofs read steeper/heavier than the documented medium-pitched bungalow roofs
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
One-story clapboard bungalow with south extension, low rear addition, front porch on tall square piers with short pillars, lattice gable vent and discrete double-hung windows is recognisable, especially in opposite render. Porch roof/gable junction is messy and sidelights are a single door panel. Assumptive nearest (score 29.5, 10.5 m) caps footprint at 2.5; garage flagged unmodelled.

## Regression / detail check
Regression/detail: side window rhythm regular, piers/pillars seated, chimney seated; roof-intersection complexity exceeds evidence clarity.

## Re-judge (stage-5, separate re-judge, az8-6)
Evidence: cache-az8-6 Section 7/photos, front+opposite renders of candidate.gltf (= rounds/stage-5.gltf), README palette/identity flags, sculpt.py openings/palette, stage-3 regression check. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps footprint below pass as before.
Final scores: 3/3.5/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity assumptive nearest caps footprint fit; intersecting gable planes still messy over the front entry in front render
footprintProblem: none
Critique: Roofs lowered to medium pitch (total 6.4 to 5.5 m), central gable over house only, porch gable separated below it, perpendicular roof lowered, ten-light sidelights distinct, lattice vent in gable peak, chimney within total. Clapboard bungalow, south extension, rear addition and porch piers/pillars recognisable, clearest in opposite render. Assumptive nearest (score 29.5, 10.5 m) caps footprint at 2.5; garage flagged unmodelled.
Regression/detail check: vs stage-3: height/pitch regression corrected without irregular openings; roof intersections remain the weak silhouette detail.
