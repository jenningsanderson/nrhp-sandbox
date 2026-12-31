---
nrhp_ref: '79001559'
name: Gaspard, Leon, House
state: new-mexico
county: taos
city: Taos
address: Raton Rd.
gers_id: 369991bf-d08c-4308-b0c5-4a05eec850f5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.56461376
lat: 36.39635506
eave_height_m: 3.4
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001559.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001559.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001559
sculpt: sculpt.py
anchor:
  lon: -105.56461376
  lat: 36.39635506
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d6027b4c24645ac0ba9168b8b7324240be22090c23645ac0021654afb6324240a873452921645ac04063cb97bc32424072fe261422645ac08d429259bd3242406c58f89f21645ac075cc79c6be32424048db9d5a22645ac06e7fd360bf32424018b0897123645ac0a0b3bbf6bb324240be22090c23645ac07cddd8a2bb324240d6027b4c24645ac0ba9168b8b7324240
  bbox:
  - -105.5647155
  - 36.3962001
  - -105.564524
  - 36.3964654
publishable: false
footprint_problem: merged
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

# 79001559 — Gaspard, Leon, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Leon Gaspard House: stepped two-story adobe, flat roofs, extending vigas, front portal with carved/painted posts and Moorish arches, ogee-arch gallery window, round-arch second-story windows, semi-circular extending front bay with pointed-arch windows, rear Pueblo Revival low massing/portal/rectangular windows, exterior stairs to second story. Photos viewed: NW/SW facades, north front facade with semicircular bay.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `369991bf-d08c-4308-b0c5-4a05eec850f5` v4, score 37.0, dist 3.0 m,
area 221.6 m², name None, evidence ['dist 3.0m'].
Top candidate score37.0 dist3.0m area221.6m2, margin 29.1 over next; size consistent with house + low attached section.
Anchor = footprint ring vertex-mean (-105.56461376, 36.39635506), never the NRHP point
(-105.56458916699995, 36.39622261000005).
Footprint problem: low attached section merged; semicircular bay approximated.

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.55×10.72 m plan on footprint axes
   (u at 67.5°, front at +v), flat roof, eave 3.4 m / total 6.6 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 3.4 m / total 6.6 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Semicircular bay attached to front wing with pointed-arch windows and cap; portal attached to lower wing face with Moorish arches on back wall; ogee/round-arch upper windows on upper-volume face; exterior stair; rear windows on footprint edge. Remaining: ogee profile approximated by arch; carved posts simplified to columns.

## Stage 6 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Outline demoted to a low wall; semicircular bay rebuilt smoother (24 segments) with pointed gothic windows on tangent chords of the bay curve and a cap ring, Moorish portal arches and ogee/round-arch upper windows enlarged on the actual wing faces, carved capitals on portal posts, low attached section demoted, rear windows proud on the rear face; stucco with explicit baseColorFactor. Remaining: ogee profile approximated; low section merged in footprint.
