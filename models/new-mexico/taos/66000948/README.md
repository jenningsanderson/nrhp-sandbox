---
nrhp_ref: '66000948'
name: Carson, Kit, House
state: new-mexico
county: taos
city: Taos
address: Kit Carson Ave.
gers_id: 1230c3a9-af67-4c49-8a7e-6b5e2669b190
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.57249483
lat: 36.40709133
eave_height_m: 3.3
total_height_m: 3.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000948.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000948.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000948
sculpt: sculpt.py
anchor:
  lon: -105.57249483
  lat: 36.40709133
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ee7893dfa2645ac06abc749318344240d02b9e7aa4645ac0dbfb54151a3442400cace3f8a1645ac0259529e6203442402a91442fa3645ac0a182c30b22344240d5b48b69a6645ac0b2683a3b19344240beda519ca3645ac0c53bc09316344240ee7893dfa2645ac06abc749318344240
  bbox:
  - -105.572657
  - 36.406939
  - -105.572386
  - 36.407289
publishable: false
footprint_problem: split
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8d9336c-c46a-4b8b-ba4c-eb2857c5f2fd
  judge_agent: a20b998c-6845-4f84-9089-d4cd2f2710fb
  fix_agent: 645ee873-8826-447a-8a6e-b7408728e9c0
  rejudge_agent: 3bef84d5-fae2-4d57-b961-cc1fa3110749
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 66000948 — Carson, Kit, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Single-story U-shaped Spanish Colonial adobe, right arm facing Kit Carson Ave, c.150ft square tract, flat roof, portal along street front, small windows/doors to street, interior placita with portal on rear wing. Photos viewed: street facade with portal, placita looking north across patio.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `1230c3a9-af67-4c49-8a7e-6b5e2669b190` v1, score 35.6, dist 4.4 m,
area 354.5 m², name None, evidence ['dist 4.4m'].
Top candidate score35.6 dist4.4m area354.5m2, margin only 2.1 over 322.4m2 neighbour to NW - the two footprints appear to be split arms/wings of the U; chosen footprint is the southern/street arm. Provisional: full U not in one footprint.
Anchor = footprint ring vertex-mean (-105.57249483, 36.40709133), never the NRHP point
(-105.57269693999996, 36.40700233000007).
Footprint problem: U-plan split across footprints; modelled street arm only.

## Model / stages / palette / heights

1. Massing: footprint-rooted 37.64×19.14 m plan on footprint axes
   (u at 252.7°, front at +v), flat roof, eave 3.3 m / total 3.8 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 3.3 m / total 3.8 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

U-plan: street/rear/west wings around placita inside footprint; street portal segmented along and attached to street footprint edge; placita portal on rear wing; street door/windows on wall plane. Remaining: U arms inferred, footprint covers street arm chiefly.

## Stage 6 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Street arm kept full height with enlarged door/windows on the street footprint edge and a thicker-column street portal attached along it; rear/west U arms demoted and stepped down, light placita floor and placita portal with doors/windows proud on the rear wing face; stucco with explicit baseColorFactor. The U-plan is documented, but the rear/west arm placement beyond the street-arm footprint is inferred, not documented fact. Remaining: split footprint.
