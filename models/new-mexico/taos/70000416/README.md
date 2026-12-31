---
nrhp_ref: '70000416'
name: San Francisco de Assisi Mission Church
state: new-mexico
county: taos
city: Ranchos de Taos
address: The Plaza
gers_id: 33a73759-fef8-4cda-b4d8-b695362f92b0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.60841538
lat: 36.3584628
eave_height_m: 9.0
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000416.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000416.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000416
sculpt: sculpt.py
anchor:
  lon: -105.60841538
  lat: 36.3584628
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000ddcd531df2665ac04ab2b38de42d42407e52edd3f1665ac0bb3f83f2e32d4240e3cc0aa0f3665ac0a4d5da45e22d42402a9611cdf2665ac0fe542646e02d42405b09dd25f1665ac0f216fec2e12d42404a76114bef665ac01d8eaed2dd2d424086915ed4ee665ac0b205ce63de2d42406e803e36ee665ac08fed6b13dd2d424080eecb99ed665ac01d8eaed2dd2d42409eedd11bee665ac064c4aae6de2d4240578627aaed665ac0e7feea71df2d4240c1334690ef665ac02cfb647be32d42405036e50aef665ac0626a4b1de42d4240dfed30dcef665ac0840ce4d9e52d42406d8e739bf0665ac0e400b0f0e42d4240b4c70be9f0665ac0d8ae1a95e52d42400179c086f1665ac02b93d04ce62d4240077b1343f2665ac0f0c2d66ce52d4240ddcd531df2665ac04ab2b38de42d4240
  bbox:
  - -105.6086197
  - 36.3583092
  - -105.608252
  - 36.3585907
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8d9336c-c46a-4b8b-ba4c-eb2857c5f2fd
  judge_agent: a20b998c-6845-4f84-9089-d4cd2f2710fb
  fix_agent: 645ee873-8826-447a-8a6e-b7408728e9c0
  rejudge_agent: 3bef84d5-fae2-4d57-b961-cc1fa3110749
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000416 — San Francisco de Assisi Mission Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

San Francisco de Assisi, Ranchos de Taos (c.1772/1816): white-stuccoed adobe church 120ft long, exceptionally massive walls, east front with twin bell towers, wide buttresses full width of towers flanking arched entrance portal with double paneled doors, single choir window in east facade, beehive-curved buttresses at transept corners, wide buttress against west apse, one large window each nave side wall, clerestory over nave roof, forecourt with thick adobe walls. Photos viewed: east front twin towers, north side.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `33a73759-fef8-4cda-b4d8-b695362f92b0` v2, score 39.4, dist 74.2 m,
area 440.0 m², name San Francisco De Asissi Church, evidence ['polygon-overlap 0.58 of footprint', "name-sim 0.88 'San Francisco De Asissi Church'"].
REASSIGNED within candidates: top candidate score120 is named 'Ranchos De Taos Post Office' - rejected as wrong building despite point-in-footprint (NRHP point/polygon covers plaza block). Chosen candidate 2 score39.4 named 'San Francisco De Asissi Church', area440m2, bbox c.33x31m consistent with 120ft church + transepts; dist74.2m reflects NRHP point at plaza/post-office side, not church. Same GERS is top candidate for Ranchos de Taos Plaza district 78001830 (district, not sculpted) - no duplicate sculpt.
Anchor = footprint ring vertex-mean (-105.60841538, 36.3584628), never the NRHP point
(-105.60828172222678, 36.35931121240196).
Footprint problem: outline includes transept/apse massing; forecourt wall not distinct.

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.54×36.12 m plan on footprint axes
   (u at 221.8°, front at +v), flat roof, eave 9.0 m / total 13.5 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 9.0 m / total 13.5 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

White stucco (was tan); twin towers moved inside footprint flanking entrance tongue, arched portal + single choir window on east-front edge, one window per nave side, beehive/apse buttresses as cylinders, clerestory stepped. Remaining: forecourt wall not in footprint; nave mass still simplified.

## Stage 6 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Full-height merged shell removed; nave and demoted transept stepped with parapets, clerestory above nave, beehive/apse buttresses tapered in three cylinder steps, twin towers with larger arched bell openings and crosses, entrance buttress mass with arched portal and single choir window on its front face, one enlarged window proud on each nave side wall, low forecourt wall segments with a gate gap; white stucco with explicit baseColorFactor. Remaining: outline still oversize for the transept; forecourt placement approximate.
