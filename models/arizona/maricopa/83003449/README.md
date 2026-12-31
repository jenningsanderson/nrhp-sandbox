---
nrhp_ref: '83003449'
name: Anderson, Helen, House
state: arizona
county: maricopa
city: Phoenix
address: 149 W. McDowell Rd.
gers_id: 01c1d4a1-6d33-46dd-be93-4e411c134b28
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07801615
lat: 33.46553261
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003449.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003449.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003449
sculpt: sculpt.py
anchor:
  lon: -112.07801615
  lat: 33.46553261
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000004e2db6a4fe045cc00e25a47f93bb404055dcb8c5fc045cc07965cd7e93bb40408b7c4dc5fc045cc0e8983d1a98bb40404900edfdfc045cc0e8983d1a98bb40407fa081fdfc045cc06a2fa2ed98bb404036bdd584fe045cc0ffee78ee98bb4040011d4185fe045cc0e2934e2498bb4040138832affe045cc0e2934e2498bb4040138832affe045cc0069e7b0f97bb4040fa42c879ff045cc09b5d521097bb4040c5a2337aff045cc0c686133d95bb404084cd4aa4fe045cc0c686133d95bb40404e2db6a4fe045cc00e25a47f93bb4040
  bbox:
  - -112.0780931
  - 33.4654387
  - -112.0779279
  - 33.4656046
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

# 83003449 — Anderson, Helen, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

NPS inventory Section 7 (Photos PDF not digitized). English Cottage Revival, stucco, picturesque combination gablets/gables/dormers/large roof planes, rolled eaves, wood shingles simulating thatch (green woven), casement windows small lights singly/paired, brick entrance steps/details, tall chimney battered top, infilled porch, metal awnings (later).

## Match decision

Chosen GERS `01c1d4a1-6d33-46dd-be93-4e411c134b28` v2, score 21.7, dist 18.3 m,
area 219.0 m², sources OpenStreetMap, Microsoft ML Buildings.
REASSIGNED: nearest Western States Ticket (143 W McDowell) and Locksmith (137 W) rejected; chosen Sauvage-named footprint at 149 W McDowell, in the Helen Anderson House (cited substitute), score21.7 dist18.3. identity_held, duplicate point with LDS ref flagged.
Anchor = footprint ring vertex-mean (-112.07801615, 33.46553261), never the NRHP point
(-112.07774024899999, 33.46563077500008).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled bounds u -7.5..8.6,
   v -10.8..8.4 m, u at 0°, roof/massing per nomination.
2. Openings/features: panelized (<=1.6 m) flat dark openings with proud trim
   backing on modelled walls only, denser regular rhythm incl. secondary
   elevations, doors/porches/bays as documented.
3. Refinement: bands/cornices/parapets, chimneys seated within total height,
   dormers/balconies/columns seated, signs lettering not modelled.

5. Stage-5 fix: small-light casements singly/paired (0.42-0.55 m) replace large regular windows; cross-gabled east bay + two small gablets break generic block; rolled-eave bands on all wings; battered chimney base, top within total; documented later metal awnings + entrance-step base added. Identity cap unchanged.

Palette WALL [0.86, 0.8, 0.68, 1] / ROOF [0.38, 0.42, 0.3, 1] / ACCENT dark glass [0.2, 0.22, 0.2, 1], TEXTURE stucco,
from documented materials above. Heights eave 4.4 m / total 7.2 m:
Eave 4.4/total 7.2m from picturesque steep cottage roof + tall chimney; chimney top = total. Gaps/inference flagged in held_reason and match decision; unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos
(or cited substitute where flagged) were sufficient for massing/openings.

## Judge reviews

# Judge review — 83003449 Anderson, Helen, House

Independent judge (did not sculpt), Arizona tranche az8-6 (Maricopa). Evidence: cache-az8-6 Section 7 text + photos where digitized; README identity flags govern footprint caps (assumptive/reassigned/merged/thin-margin/complex/inferred capped below pass). Front and opposite renders of candidate.gltf compared with evidence and sculpt.py palette; renderer ignores wall texture, so materials judged from palette/texture choice in sculpt.py, openings checked visible in renders.

Scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: generic large gable block with large regular windows versus the picturesque English Cottage Revival of gablets, rolled eaves and small-light casements singly/paired; identity reassigned by address/name convergence
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Photos PDF not digitized, so judgement is Section 7 only. Green woven thatch-simulating shingle roof, stucco walls, three dormers, intersecting gables and tall chimney are present, but the main mass is too regular/large, casement scale is lost, and infilled porch / brick entrance steps / later metal awnings are absent. Chosen Sauvage-named footprint score 21.7 at 18.3 m with duplicate-point flag caps footprint at 2.5.

## Regression / detail check
Regression/detail: openings regular, dormers seated, chimney top = total height; no invented ornament, but picturesque silhouette is smoothed into intersecting gables.

## Re-judge (stage-5, separate re-judge, az8-6)
Evidence: cache-az8-6 Section 7/photos, front+opposite renders of candidate.gltf (= rounds/stage-5.gltf), README palette/identity flags, sculpt.py openings/palette, stage-3 regression check. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps footprint below pass as before.
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity reassignment caps footprint fit; picturesque cottage still smoothed into large intersecting green roof planes
footprintProblem: none
Critique: Photos not digitized, Section 7 only. Small-light casements singly/paired, cross-gabled east bay, gablets, rolled-eave bands, battered chimney, metal awnings and entrance steps now read in front/opposite renders; stucco + green woven thatch-simulating roof palette correct. Chosen footprint score 21.7 at 18.3 m with duplicate-point flag caps footprint at 2.5.
Regression/detail check: vs stage-3: opening scale corrected without irregular overlap; gablets/awnings are documented, not invented complexity. Chimney top within total height.
