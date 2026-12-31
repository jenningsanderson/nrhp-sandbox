---
nrhp_ref: '95000463'
name: Meyers House
state: new-mexico
county: sierra
city: Hillsboro
address: Main St. N side between 4th and 5th Aves.
gers_id: 8ba6911c-1bd1-4d8a-a6c2-6021d70cda7c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.57162172
lat: 32.91996335
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000463.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000463.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000463
sculpt: sculpt.py
anchor:
  lon: -107.57162172
  lat: 32.91996335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003d8cfff194e45ac0127e4ee6c47540409bbc129296e45ac0cbff9a62c4754040186bc9f495e45ac07bbdfbe3bd754040f0da4a5494e45ac02e4ec642be7540403d8cfff194e45ac0127e4ee6c4754040
  bbox:
  - -107.5716901
  - 32.9198575
  - -107.5715533
  - 32.9200714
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

# 95000463 — Meyers House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

L-shaped one-story Late Victorian Vernacular adobe, front + intersecting cross-gable metal roof, faces south from north side Main St, front porch within L sheltering east-facing door, squared posts with high bases/brackets, pair of 1/1 windows under front gable, other 1/1 and 2/2 windows, concrete-block shed-roof rear addition, picket fence. Photos 1-4 viewed (dark-stained walls).
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `8ba6911c-1bd1-4d8a-a6c2-6021d70cda7c` v1, score 31.9, dist 8.1 m,
area 208.3 m², name None, evidence ['dist 8.1m'].
Nearest dist8.1m on Main St north side (road evidence), score31.9; 22.7x9.4m house-scale. Note same GERS appears as Webster candidate 3; assigned here by proximity/address side.
Anchor = footprint ring vertex-mean (-107.57162172, 32.91996335), never the NRHP point
(-107.57150864499994, 32.92007420700003).
Footprint problem: L-plan not distinct in rectangular ML footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.67×9.43 m plan on footprint axes
   (u at -81.0°, front at -u), gable_u roof, eave 3.6 m / total 5.7 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: cross gable, porch, chimney.

Heights: Eave 3.6/total 5.7m from photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Pale beige rectangle corrected to dark-stained walls (0.30/0.20/0.14, clapboard) with pale trim frames; L-plan cross gables with rear notch, front porch in L on squared posts with high bases sheltering east-facing door, paired front-gable windows, concrete-block rear addition.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Front porch in the L enlarged (deck, roof, beam, high post bases, brackets) with larger door and a window beside it; paired front windows enlarged as box openings; rear concrete-block addition demoted in light block trim against the dark-stained walls.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
