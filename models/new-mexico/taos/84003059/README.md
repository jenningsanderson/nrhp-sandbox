---
nrhp_ref: '84003059'
name: Red River Schoolhouse
state: new-mexico
county: taos
city: Red River
address: High St.
gers_id: e68cb485-dcf1-4e7d-bba8-1e84423d11d0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.40060655
lat: 36.7065997
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003059.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003059.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003059
sculpt: sculpt.py
anchor:
  lon: -105.40060655
  lat: 36.7065997
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000040b3356ca5595ac07e4f519a725a4240832161cea2595ac0e5deb2f96e5a4240ddb419a7a1595ac08b8d791d715a42409a46ee44a4595ac024fe17be745a424040b3356ca5595ac07e4f519a725a4240
  bbox:
  - -105.4007216
  - 36.7065117
  - -105.4004915
  - 36.7066877
publishable: false
footprint_problem: too-big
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
  sculptor_agent: b8d9336c-c46a-4b8b-ba4c-eb2857c5f2fd
  judge_agent: a20b998c-6845-4f84-9089-d4cd2f2710fb
  fix_agent: 645ee873-8826-447a-8a6e-b7408728e9c0
  rejudge_agent: 3bef84d5-fae2-4d57-b961-cc1fa3110749
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003059 — Red River Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Red River Schoolhouse: rectangular one-story frame building on raised concrete basement (c.5ft), hipped wood-shingle roof, projecting entrance vestibule (11ft square) surmounted by frame belfry with square louvered openings + hipped roof, pressed-metal rusticated-stone siding, paired front windows either side of vestibule, three windows each east/west, none north, double paneled door, classroom 30x24ft. Photo viewed: looking NW, hipped roof/belfry, coal-wood shed at rear. NOTE building moved in 1999 to present site behind library (secondary source) - footprint may be moved building.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `e68cb485-dcf1-4e7d-bba8-1e84423d11d0` v2, score 17.8, dist 22.2 m,
area 186.1 m², name None, evidence ['dist 22.2m'].
REASSIGNED / duplicate-point split: NRHP point and UTM are identical to Young House 84003063 (copy error). Top candidate score36.6 area652.5m2 south/Main St merged block assigned to Young House; chosen candidate 1 score17.8 dist22.2m area186.1m2 north/High St side, rectangular, consistent with schoolhouse+vestibule on raised basement. Provisional - verify against current moved site.
Anchor = footprint ring vertex-mean (-105.40060655, 36.7065997), never the NRHP point
(-105.40058482999996, 36.70629128600007).
Footprint problem: oversize vs 11x9m schoolhouse; moved-building identity provisional.

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.87×9.61 m plan on footprint axes
   (u at 139.5°, front at +v), hip roof, eave 4.6 m / total 7.4 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 4.6 m / total 7.4 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Main block at documented scale inside oversize footprint; basement reduced to low trim band (white accent removed); paired front windows, three per side, none rear; vestibule/belfry with louvered openings on all faces, entrance steps; stone-siding texture. Remaining: moved-building identity provisional; footprint still oversize.

## Stage 6 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Pressed-metal stone siding recoloured grey-tan (was too red-brown) with explicit baseColorFactor; basement reduced to a thinner band, oversize footprint remainder shown only as a low yard plane, paired front and three-per-side windows (none rear), vestibule door, steps and belfry louvers enlarged and proud on the actual faces. Remaining: oversize footprint and provisional moved-building identity, not presented as documented fact.
