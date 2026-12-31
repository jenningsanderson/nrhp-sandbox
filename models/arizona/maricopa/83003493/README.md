---
nrhp_ref: '83003493'
name: Pierce, Harry E., House
state: arizona
county: maricopa
city: Phoenix
address: 632 N. 3rd Ave.
gers_id: 41c6a580-bc2c-4708-9bf4-ffbd4f1593bd
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0780538
lat: 33.45626755
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003493.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003493.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003493
sculpt: sculpt.py
anchor:
  lon: -112.0780538
  lat: 33.45626755
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000d03648d2ff045cc0d086b2a668ba4040b867a73000055cc0654689a768ba4040d6c56d3400055cc0f04fa91265ba4040d122dbf9fe045cc09d514e0f65ba40409b8246fafe045cc0bb3ce7b864ba404060e05e3efe045cc0fcfd62b664ba40401fdac70afe045cc0fc87992265ba4040ccf8ad8cfc045cc014ca671e65ba404079fa5289fc045cc09bcf149568ba404012b644d3fe045cc0ad0cf49a68ba404012b644d3fe045cc0472dded968ba4040d03648d2ff045cc0066c62dc68ba4040d03648d2ff045cc0d086b2a668ba4040
  bbox:
  - -112.0781375
  - 33.4561985
  - -112.0779136
  - 33.4563251
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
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

# 83003493 — Pierce, Harry E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

NPS inventory Section 7 + Photos 1 viewed. Large two-story brick Colonial Revival/Queen Anne, rectangular box mass broken front by octagonal bay through porch roof to second floor, bell-cast hipped roof deep soffitted overhangs repeated wrap-around porch, Tuscan columns rusticated pedestals plain entablature, pressed concrete block foundation/pedestals, narrow double-hung segmental-arch windows, two major front triple windows, south wrap porch enclosed, two-story rear screen porch wood.

## Match decision

Chosen GERS `41c6a580-bc2c-4708-9bf4-ffbd4f1593bd` v2, score 23.9, dist 16.1 m,
area 255.6 m², sources OpenStreetMap, Microsoft ML Buildings.
Nearest <=25m assumptive score23.9 dist16.1 area256; northern of two similar houses, address order vs Oldaker 649 convergence. identity_held.
Anchor = footprint ring vertex-mean (-112.07805380, 33.45626755), never the NRHP point
(-112.07778384699998, 33.45611519700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled bounds u -8.2..13.4,
   v -8.0..6.8 m, u at 0°, roof/massing per nomination.
2. Openings/features: panelized (<=1.6 m) flat dark openings with proud trim
   backing on modelled walls only, denser regular rhythm incl. secondary
   elevations, doors/porches/bays as documented.
3. Refinement: bands/cornices/parapets, chimneys seated within total height,
   dormers/balconies/columns seated, signs lettering not modelled.

5. Stage-5 fix: octagonal bay attached to front wall, through porch roof to second floor with flat cornice ring at eave (capped-turret cone removed); enclosed south wrap porch full-height glazed; two-story wood rear screen porch added within modelled bounds; two major front triple windows per floor.

Palette WALL [0.52, 0.3, 0.23, 1] / ROOF [0.4, 0.34, 0.29, 1] / ACCENT dark glass [0.16, 0.18, 0.2, 1], TEXTURE brick,
from documented materials above. Heights eave 6.4 m / total 9.0 m:
Eave 6.4/total 9.0m two-story + bell-cast hip roof. Gaps/inference flagged in held_reason and match decision; unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos
(or cited substitute where flagged) were sufficient for massing/openings.

## Judge reviews

# Judge review — 83003493 Pierce, Harry E., House

Independent judge (did not sculpt), Arizona tranche az8-6 (Maricopa). Evidence: cache-az8-6 Section 7 text + photos where digitized; README identity flags govern footprint caps (assumptive/reassigned/merged/thin-margin/complex/inferred capped below pass). Front and opposite renders of candidate.gltf compared with evidence and sculpt.py palette; renderer ignores wall texture, so materials judged from palette/texture choice in sculpt.py, openings checked visible in renders.

Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: octagonal front bay reads as a capped turret through the porch roof, and the enclosed south wrap porch / two-story rear screen porch are omitted; identity assumptive
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Large two-story brick box, bell-cast hipped roof with deep soffit band, wrap-around porch with Tuscan columns on pedestals and entablature, and tall segmental-arch windows read well in both views. Triple front windows are not distinct. Assumptive nearest (score 23.9, 16.1 m, northern of two similar houses) caps footprint at 2.5.

## Regression / detail check
Regression/detail: column/window rhythm regular, bay seated through porch roof; turret-like cap is a silhouette detail error to fix, not a spire/statue.

## Re-judge (stage-5, separate re-judge, az8-6)
Evidence: cache-az8-6 Section 7/photos, front+opposite renders of candidate.gltf (= rounds/stage-5.gltf), README palette/identity flags, sculpt.py openings/palette, stage-3 regression check. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps footprint below pass as before.
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity assumptive nearest caps footprint fit; octagonal bay still small against the large brick box
footprintProblem: none
Critique: Octagonal bay now attached to front wall through porch roof to second floor with flat cornice ring (capped-turret cone removed), enclosed south wrap porch full-height glazed, two-story rear screen porch added, front triple windows per floor. Bell-cast hip, Tuscan columns on pedestals and segmental-arch windows retained. Assumptive nearest (score 23.9, 16.1 m) caps footprint at 2.5.
Regression/detail check: vs stage-3: turret silhouette error removed; added porches are documented, column/window rhythm regular.
