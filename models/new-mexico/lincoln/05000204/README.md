---
nrhp_ref: '05000204'
name: Paden's Drug Store
state: new-mexico
county: lincoln
city: Carrizozo
address: 1200-1208 E Ave.
gers_id: 5a2c759e-ba18-4665-91e5-e74c25e3e5bc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.87881572
lat: 33.64316849
eave_height_m: 7.4
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000204.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000204.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000204
sculpt: sculpt.py
anchor:
  lon: -105.87881572
  lat: 33.64316849
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005726fc523f785ac01ddebded53d240407afcdea63f785ac0881ee7ec53d24040861dc6a43f785ac0d14ce60e51d2404076d2b1393d785ac04ecaee1351d240409f515f3b3d785ac0a0a86c5853d240400a61dadc3d785ac07629bf5653d2404069801cde3d785ac0f2cea10c55d24040ece5d2533f785ac09fd0460955d240405726fc523f785ac01ddebded53d24040
  bbox:
  - -105.878885
  - 33.6430987
  - -105.8787369
  - 33.6432205
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000204 — Paden's Drug Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

1909/1917 two-story brick two-part commercial block, SW corner E Ave/12th, east facade plate-glass storefront with brick pilasters, canted NE corner entry, wood awning east+north, 3 upper 6/6 windows, stepped brick parapet/cornice, clay-tile side/rear walls, NW bank of 4 upper windows (operating room), exterior south stairs, small cinderblock south addition; separate small 1-story wood office south is second contributing building not in this footprint. Photos 1-4 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `5a2c759e-ba18-4665-91e5-e74c25e3e5bc` v2, score 90.0, dist 0.0 m,
area 155.5 m², name None, evidence ['point-in-footprint', 'dist 0.0m'].
Point-in-footprint score90 chosen; named 'Paden's Drug Store' candidate 201m south rejected as misplaced name (address/corner, canted-corner plan and point converge here). Office building flagged, not modelled (matched building only).
Anchor = footprint ring vertex-mean (-105.87881572, 33.64316849), never the NRHP point
(-105.87884722499996, 33.643143864000024).
Footprint problem: complex: office (2nd contributing) outside footprint; footprint notch approximates canted corner.

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.37×16.3 m plan on footprint axes
   (u at -22.7°, front at +u), flat roof, eave 7.4 m / total 8.3 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: awning, cornice, stepped parapets, chimney, entry steps.

Heights: Eave 7.4/total 8.3m stepped parapet from two-story form + photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Pitched roof deleted: flat parapeted red-brick block, plate-glass storefront between pilasters, canted corner entry prism with diagonal door, east+north awnings, 3 upper 6/6 + NW bank of 4, stepped parapet/cornice, cinderblock addition in trim.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Canted NE corner enlarged with 1.65m door as box opening on the canted wall plane; stepped parapet raised to three steps with dentil cornice; pilasters widened with caps; cinderblock addition demoted to 2.9m (separate contributing office remains absent — not in this footprint, flagged); stone trim factor explicit.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
