---
nrhp_ref: '83003472'
name: Elizabeth Seargeant-Emery Oldaker House
state: arizona
county: maricopa
city: Phoenix
address: 649 N. 3rd Ave.
gers_id: 4b749eec-ebe1-4746-92b1-f1ab61bca306
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07741322
lat: 33.45647411
eave_height_m: 3.9
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003472.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003472.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003472
sculpt: sculpt.py
anchor:
  lon: -112.07741322
  lat: 33.45647411
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000acde86bdf5045cc09f3e5d386bba4040132631adf2045cc0463b133f6bba404007054aaff2045cc0fdb0efd46dba4040cbec985ff2045cc09270c6d56dba40402b0cdb60f2045cc00e44bbaf6fba4040d70748eaf3045cc0bb4560ac6fba40400ca8dce9f3045cc08c378d486fba40403b545392f5045cc0383932456fba4040a6947c91f5045cc015ab06616eba40406a1d0bc0f5045cc015ab06616eba40400bfec8bef5045cc04b68dce56cba4040acde86bdf5045cc09f3e5d386bba4040
  bbox:
  - -112.0774994
  - 33.4563971
  - -112.0772933
  - 33.4565334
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

# 83003472 — Elizabeth Seargeant-Emery Oldaker House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

Inventory form in Photos PDF Section 7 + inset photo toward SE (Text not digitized). Brick Craftsman bungalow, wood-shingle gabled main roof shingled gable street facade bellcast eaves, brackets notched fascia rafters, gable pair casement diamond panes + balconet, hipped bellcast roof intersects main left covering corner porch, paired slender wood columns on low solid railing, modillion blocks gable base, segmental-arch masonry openings radial voussoirs, street casements diamond panes, other double-hung diamond upper/single lower, projecting ground-to-gable panel + corner pilasters right of porch, brick sill band integrating three street windows.

## Match decision

Chosen GERS `4b749eec-ebe1-4746-92b1-f1ab61bca306` v2, score 30.1, dist 9.9 m,
area 254.2 m², sources OpenStreetMap, Microsoft ML Buildings.
Nearest <=25m assumptive score30.1 dist9.9 area254 brick bungalow convergence. identity_held.
Anchor = footprint ring vertex-mean (-112.07741322, 33.45647411), never the NRHP point
(-112.07725204799999, 33.45661587300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled bounds u -8.4..11.5,
   v -8.9..7.0 m, u at 0°, roof/massing per nomination.
2. Openings/features: panelized (<=1.6 m) flat dark openings with proud trim
   backing on modelled walls only, denser regular rhythm incl. secondary
   elevations, doors/porches/bays as documented.
3. Refinement: bands/cornices/parapets, chimneys seated within total height,
   dormers/balconies/columns seated, signs lettering not modelled.

5. Stage-5 fix: corner porch opened (low railings + paired columns east and south, entry/window on inner wall); porch hip shrunk to porch footprint and tucked clear of main gable slope, removing collision/pale junction patch; flat trim diamond panes on street casements.

Palette WALL [0.55, 0.32, 0.24, 1] / ROOF [0.42, 0.34, 0.28, 1] / ACCENT dark glass [0.16, 0.18, 0.2, 1], TEXTURE brick,
from documented materials above. Heights eave 3.9 m / total 7.0 m:
Eave 3.9/total 7.0m 1.5-story bungalow + steep shingled gable. Gaps/inference flagged in held_reason and match decision; unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos
(or cited substitute where flagged) were sufficient for massing/openings.

## Judge reviews

# Judge review — 83003472 Elizabeth Seargeant-Emery Oldaker House

Independent judge (did not sculpt), Arizona tranche az8-6 (Maricopa). Evidence: cache-az8-6 Section 7 text + photos where digitized; README identity flags govern footprint caps (assumptive/reassigned/merged/thin-margin/complex/inferred capped below pass). Front and opposite renders of candidate.gltf compared with evidence and sculpt.py palette; renderer ignores wall texture, so materials judged from palette/texture choice in sculpt.py, openings checked visible in renders.

Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: intersecting hip over the corner porch collides with the main street gable, leaving a pale patch at the roof junction and merging porch mass into the main block; identity assumptive nearest
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Brick Craftsman character reads: shingled gable to street, bellcast eaves, brackets, gable casement pair with balconet sill, paired slender porch columns on low solid railing, segmental-arch openings. Diamond panes are flat dark panels. Assumptive nearest (score 30.1, 9.9 m) caps footprint at 2.5.

## Regression / detail check
Regression/detail: window/column rhythm regular and brackets present, but roof-junction complexity is a regression risk; balconet is a sill only, no invented signage.

## Re-judge (stage-5, separate re-judge, az8-6)
Evidence: cache-az8-6 Section 7/photos, front+opposite renders of candidate.gltf (= rounds/stage-5.gltf), README palette/identity flags, sculpt.py openings/palette, stage-3 regression check. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps footprint below pass as before.
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity assumptive nearest caps footprint fit; balconet remains a sill only
footprintProblem: none
Critique: Corner porch opened with low railings and paired columns east/south, porch hip shrunk clear of the main street gable removing the pale junction patch, trim diamond panes on street casements. Brick palette, shingled gable, bellcast eaves, brackets and segmental-arch openings read in both renders. Assumptive nearest (score 30.1, 9.9 m) caps footprint at 2.5.
Regression/detail check: vs stage-3: roof-collision regression removed, window/column rhythm regular, no spurious signage/spire.
