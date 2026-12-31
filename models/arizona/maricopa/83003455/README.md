---
nrhp_ref: '83003455'
name: Concrete Block House
state: arizona
county: maricopa
city: Phoenix
address: 614 N. 4th Ave.
gers_id: 115eb1ea-c798-495e-9b1d-0ebf440c1f42
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity held: footprint reassigned from removed twin 83003457;
  duplicate-GERS risk flagged'
lon: -112.0792498
lat: 33.4553286
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003455.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003455.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003455
sculpt: sculpt.py
anchor:
  lon: -112.0792498
  lat: 33.4553286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a32996b613055cc07562c55f49ba4040a32996b613055cc006572f7546ba4040e0c3808010055cc006572f7546ba4040e0c3808010055cc07562c55f49ba4040a32996b613055cc07562c55f49ba4040
  bbox:
  - -112.0793282
  - 33.4552752
  - -112.0791322
  - 33.4553642
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity held: footprint reassigned from removed twin
    83003457; duplicate-GERS risk flagged'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003455 — Concrete Block House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

Inventory form in Photos PDF Section 7 + inset photo (Text not digitized). Duplicate of 618 N 4th Ave: bungalow, porch entire street facade, hipped roof over main+porch, classical architrave on four square Tuscan columns, hipped dormer louvered ventilators street slope, solid porch railing, steps stepped cheek blocks, rectangular openings concrete lintels/sills, double-hung, diamond beveled lights porch windows, pressed concrete block simulating stone running bond.

## Match decision

Chosen GERS `115eb1ea-c798-495e-9b1d-0ebf440c1f42` v2, score 8.6, dist 31.4 m,
area 179.1 m², sources OpenStreetMap, Microsoft ML Buildings.
REASSIGNED: nearest 864m2 h10.8 merged apartment block (demolished twin 618-620 site) rejected; chosen remaining 179m2 cottage footprint score8.6 dist31.4, twin demolished/delisted cited, size/form convergence. identity_held; duplicate GERS with removed 83003457 flagged, that ref not sculpted.
Anchor = footprint ring vertex-mean (-112.07924980, 33.45532860), never the NRHP point
(-112.07896115899996, 33.45560890100006).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled bounds u -7.7..11.3,
   v -6.3..4.3 m, u at 0°, roof/massing per nomination.
2. Openings/features: panelized (<=1.6 m) flat dark openings with proud trim
   backing on modelled walls only, denser regular rhythm incl. secondary
   elevations, doors/porches/bays as documented.
3. Refinement: bands/cornices/parapets, chimneys seated within total height,
   dormers/balconies/columns seated, signs lettering not modelled.

5. Stage-5 fix (identity-capped, geometry/materials only): pressed concrete-block palette/texture (stone simulation, running bond) with block course lines, projecting concrete lintels/sills, flat trim diamond beveled lights on porch windows, dormer louver slats. Identity/duplicate-GERS cap unchanged.

Palette WALL [0.8, 0.76, 0.68, 1] / ROOF [0.42, 0.36, 0.3, 1] / ACCENT dark glass [0.17, 0.19, 0.21, 1], TEXTURE ashlar,
from documented materials above. Heights eave 3.6 m / total 6.2 m:
Eave 3.6/total 6.2m 1.5-story bungalow + hipped roof/dormer. Gaps/inference flagged in held_reason and match decision; unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos
(or cited substitute where flagged) were sufficient for massing/openings.

## Judge reviews

# Judge review — 83003455 Concrete Block House

Independent judge (did not sculpt), Arizona tranche az8-6 (Maricopa). Evidence: cache-az8-6 Section 7 text + photos where digitized; README identity flags govern footprint caps (assumptive/reassigned/merged/thin-margin/complex/inferred capped below pass). Front and opposite renders of candidate.gltf compared with evidence and sculpt.py palette; renderer ignores wall texture, so materials judged from palette/texture choice in sculpt.py, openings checked visible in renders.

Scores: 3.5/3.5/3.5/3/2 = 3.10
Verdict: HELD
Largest discrepancy: identity: 31.4 m reassignment (score 8.6) to the remaining twin-form cottage after rejecting the merged apartment block on the demolished twin's site, with duplicate-GERS flag vs removed 83003457
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Bungalow form itself is convincing: hipped roof over main block and full street porch, four square Tuscan columns, classical architrave, solid railing, steps and hipped louvered dormer. Diamond beveled porch lights and pressed-concrete-block stone simulation are lost in flat dark panels / ashlar texture. Footprint capped at 2 for the weak reassignment.

## Regression / detail check
Regression/detail: porch column spacing and window rhythm regular, dormer seated in hip slope; no complexity added without evidence.

## Re-judge (stage-5, separate re-judge, az8-6)
Evidence: cache-az8-6 Section 7/photos, front+opposite renders of candidate.gltf (= rounds/stage-5.gltf), README palette/identity flags, sculpt.py openings/palette, stage-3 regression check. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps footprint below pass as before.
Final scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: identity: 31.4 m reassignment (score 8.6) with duplicate-GERS flag vs removed twin caps footprint fit
footprintProblem: none
Critique: Bungalow form convincing in both renders: hipped roof over main block and full street porch, four Tuscan columns, architrave, solid railing, steps, hipped louvered dormer. Stage-5 pressed concrete-block stone texture/course lines, projecting lintels/sills and trim diamond beveled porch lights address the material loss. Weak reassignment caps footprint at 2.
Regression/detail check: vs stage-3: course lines/diamond trim are regular and documented; column/window rhythm unchanged, dormer seated, no invented ornament.
