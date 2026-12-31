---
nrhp_ref: '87000131'
name: Wittwer, Dr. William Frederick, House
state: new-mexico
county: valencia
city: Los Lunas
address: NM 6, W of US 85
gers_id: 810ee57b-90ab-42b1-9848-ed80a58258e3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.73655003
lat: 34.80813142
eave_height_m: 3.9
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000131.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000131.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000131
sculpt: sculpt.py
anchor:
  lon: -106.73655003
  lat: 34.80813142
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000f5b1cc6c21af5ac0f49320127467414083c2a04c23af5ac06b7ccb4175674140b80375ca23af5ac0bfc8152873674140f94e273424af5ac042a7316b736741401135d1e723af5ac0008459b274674140b2e4e08824af5ac05911da1775674140f30181ce24af5ac0f4650eee7367414023e2410e25af5ac0dc51521674674140a502dd4d26af5ac08c7f44b86e674140abf35e6b25af5ac04b06802a6e674140ed9dd15625af5ac0569a94826e674140c40ab77c24af5ac0bc1d86fb6d6741409afe36d524af5ac00a1d2a7c6c67414065ac91b822af5ac0e704c82b6b67414083f6eae321af5ac0d978b0c56e6741402a94e06822af5ac0688fbc186f6741409bc2ef4b22af5ac0a3d57f8c6f6741406ce22e0c22af5ac0bbe93b646f674140a1269fc321af5ac01a901898706741407731282e22af5ac09d6e34db70674140f5b1cc6c21af5ac0f493201274674140
  bbox:
  - -106.7367129
  - 34.8079581
  - -106.7364151
  - 34.8082659
publishable: false
footprint_problem: merged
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
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000131 — Wittwer, Dr. William Frederick, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

1904-17 vernacular adobe house now restaurant: south section approx 25x25ft stuccoed adobe, hipped corrugated-metal roof with gabled dormers south+north (single fixed pane), enclosed porches south+east, center connector 20x9ft, north section 25x14ft adobe single gable corrugated metal, 1985 hipped adobe addition north, deep-set doors/windows. Photos 1-4 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `810ee57b-90ab-42b1-9848-ed80a58258e3` v2, score 32.0, dist 8.0 m,
area 560.9 m², name 'Teofilos', evidence ['dist 8.0m'].
Nearest dist8.0m score32 on NM6 west of US85 (road evidence), named Teofilos (restaurant use documented); 560.9m2 footprint merged with restaurant additions/parking structures, provisional.
Anchor = footprint ring vertex-mean (-106.73655003, 34.80813142), never the NRHP point
(-106.73637178999996, 34.808032500000024).
Footprint problem: merged restaurant complex; prism overstates house.

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.0×27.07 m plan on footprint axes
   (u at 89.5°, front at -v), hip roof, eave 3.9 m / total 6.1 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: south/north dormers, south porch.

Heights: Eave 3.9/hip total 6.1m from photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Giant flat pyramid overhang deleted: documented sections split (south hip 25ft square with two large gabled dormers, enclosed south+east sunroom porches as glazed masses, center connector, north gable section, hipped addition); regular deep-set dark windows.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Sunroom porches rebuilt in wall material with dark box glazing (no black boxes) and slightly enlarged; connector and 1985 addition demoted against the merged restaurant footprint; dormer panes and missing connector/north openings added; stucco trim factor explicit.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
