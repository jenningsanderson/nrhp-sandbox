---
nrhp_ref: '79001541'
name: Cassidy, Daniel, and Sons General Merchandise Store
state: new-mexico
county: mora
city: Cleveland
address: NM 3
gers_id: 37d9e2f0-9236-46a0-acb6-7867c0a43b31
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.37182092
lat: 35.99463323
eave_height_m: 4.6
total_height_m: 7.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001541.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001541.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001541
sculpt: sculpt.py
anchor:
  lon: -105.37182092
  lat: 35.99463323
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000032e7e09cb575ac09fb6a1bd55ff4140749b70afcc575ac071e2506452ff41405cbbfe6ecb575ac0d1f0c1c650ff41407aa05fa5cc575ac031ebc5504eff4140fcac8d0ccd575ac0a2e826d64eff4140cc0e4cc9cd575ac085a7a1574dff41409241ee22cc575ac09e375f364bff4140348ddc89c8575ac08852318452ff4140032e7e09cb575ac09fb6a1bd55ff4140
  bbox:
  - -105.3719352
  - 35.9944828
  - -105.3716149
  - 35.9948041
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001541 — Cassidy, Daniel, and Sons General Merchandise Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

Adobe store cluster: 50ft-square store facing southeast, false front rising in three steps above pitched roof ridge, rose hard plaster over 30in adobe, sandstone foundation, main entrance centered between two large 16-light windows with white shutters, two 6/6 windows above entrance under sign, older east-third entrances in south/east walls with transoms, vault protruding SW corner; dwelling/barn in complex not modelled. Photo viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `37d9e2f0-9236-46a0-acb6-7867c0a43b31` v4, score 90.0, dist 0.0 m,
area 432.3 m², name None, evidence ['point-in-footprint', 'dist 0.0m'].
Point-in-footprint score90; footprint includes store+dwellings merged, modelled as store mass on footprint prism, flagged.
Anchor = footprint ring vertex-mean (-105.37182092, 35.99463323), never the NRHP point
(-105.37178576799994, 35.99469829100008).
Footprint problem: merged complex footprint (store+dwelling); prism follows merged outline.

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.16×18.96 m plan on footprint axes
   (u at 57.3°, front at +v), gable_v roof, eave 4.6 m / total 6.4 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: stepped false front, sign band, foundation band.

Heights: Eave 4.6/false-front total 6.4m from photo proportion. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Merged prism split into 50ft-square store + lower dwelling + SW vault; three-step false front (to 7.45m, above ridge) with sign panel/letter bars; centered door between shuttered 16-light windows, upper 6/6 pair; rose plaster wall factor, dark sash.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Three-step false front rebuilt proud of the gable (to 7.95m, step caps, sign panel with larger letter bars on its face — no longer on the roof slope); centred facade rhythm enlarged (door, shuttered 16-light windows, upper 6/6 pair) as box openings; dwelling demoted; white shutter/sign trim factor explicit.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
