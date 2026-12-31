---
nrhp_ref: '73001155'
name: San Jose de la Laguna Mission and Convento
state: new-mexico
county: valencia
city: Laguna Pueblo
address: Address unknown at this time
gers_id: 9cdcf129-3e74-4198-a751-9dc676024da3
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.38871885
lat: 35.03460921
eave_height_m: 8.6
total_height_m: 14.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001155.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001155.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001155
sculpt: sculpt.py
anchor:
  lon: -107.38871885
  lat: 35.03460921
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000006f357c8dcd85ac0e9bd8cbd728441402dea93dce1d85ac0423168d773844140f8771101e2d85ac00d52f0147284414021c610a5e2d85ac078c02b3872844140aad72d02e3d85ac0393f6ab86d8441404be9995ee2d85ac0ced02e956d84414098101890e2d85ac08e017e326b84414034c40ce8e0d85ac09aaf37d66a8441405710b9cfe0d85ac0fe5a03006c844140dbf40c86dfd85ac093beb5b86b844140179a907bdfd85ac09af7ee456a844140d0f30247ddd85ac0b2c3f3ad6a84414006f357c8dcd85ac0e9bd8cbd72844140
  bbox:
  - -107.3888555
  - 35.0344932
  - -107.3884755
  - 35.0347852
publishable: false
footprint_problem: merged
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
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73001155 — San Jose de la Laguna Mission and Convento

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

1699-1701 adobe mission church + convento: whitewashed nave, stepped/scalloped espadana facade with two bell openings and cross, choir window below, carved main doors, lower convento ranges around patio (rebuilt 1932), adobe courtyard wall/gate. Text gives interior/history detail; Photos viewed for exterior form.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `9cdcf129-3e74-4198-a751-9dc676024da3` v1, score 90.0, dist 0.0 m,
area 881.6 m², name 'Saint Joseph Catholic Church', evidence ['point-in-footprint', 'dist 0.0m'].
Point-in-footprint score90, named 'Saint Joseph Catholic Church'; 881.6m2 merged church+convento footprint is the resource.
Anchor = footprint ring vertex-mean (-107.38871885, 35.03460921), never the NRHP point
(-107.38866041399996, 35.034765063000066).
Footprint problem: merged church+convento prism; nave mass raised within.

## Model / stages / palette / heights

1. Massing: footprint-rooted 41.0×40.04 m plan on footprint axes
   (u at 37.2°, front at +v), flat roof, eave 8.6 m / total 12.4 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: raised nave, espadana + bells, cross, convento parapet.

Heights: Nave eave 8.6/espadana total 12.4m from photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Beige triangulated blob replaced by whitewashed nave + stepped espadana (four receding steps, twin arched bell openings, cross, choir window, carved doors); convento split into three lower trim ranges around patio with doors/windows; courtyard wall/gate with cross.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Nave narrowed to 13m and raised to 9.4m (was wide slab); espadana steps taller with 1.2m bell openings; convento ranges demoted to 3.4m in adobe-tan trim against the whitewashed church; courtyard wall drawn in and connected by return walls with a gate; box openings throughout.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
