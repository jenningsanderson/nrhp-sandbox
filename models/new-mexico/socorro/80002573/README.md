---
nrhp_ref: '80002573'
name: MacDonald Merchandise Building
state: new-mexico
county: socorro
city: Magdalena
address: U.S. 90
gers_id: 827ba0bb-056c-4ce1-93f5-f8d8ba6af8b5
overture_version: 1
status: finished
held_reason: null
lon: -107.24506305
lat: 34.1160692
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002573.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002573.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002573
sculpt: sculpt.py
anchor:
  lon: -107.24506305
  lat: 34.1160692
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000290a4f43afcf5ac09fa8119fe00e4140c99c1d5fb1cf5ac0a0ae4912df0e4140b8c19a14b0cf5ac090550042da0e4140182fccf8adcf5ac0904fc8cedb0e4140290a4f43afcf5ac09fa8119fe00e4140
  bbox:
  - -107.2452009
  - 34.1159282
  - -107.2449358
  - 34.1162299
additional_footprints:
- gers_id: e3b142c2-ac68-4060-97b5-b5b48fbbbb24
  overture_version: 1
  footprint_wkb_hex: 01030000000100000005000000a7a73407adcf5ac091d10149d80e4140182fccf8adcf5ac0904fc8cedb0e4140b8c19a14b0cf5ac090550042da0e4140473a0323afcf5ac092d739bcd60e4140a7a73407adcf5ac091d10149d80e4140
publishable: true
footprint_problem: split
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002573 — MacDonald Merchandise Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo street facades viewed. Magdalena Mercantile/MacDonald: two-story rectangular brown limestone, random quarried masonry street facades, rubble rear, flat roof narrow cap, red brick segmental arch fenestration sandstone sills, main entrance chamfered NE corner, irregular fenestration: east 6 lower/4 narrow upper, north 10 narrow upper, 2 wide+5 narrow lower, large painted signs north, NW corner collapsed at nomination.

## Match decision

SPLIT footprint: candidates 1 'NDN Mercantile' 231.1m2 + 0 'Salome Store Warehouse' 169.1m2 share an edge and together form the rectangular mercantile; name on candidate 0 is misplaced (Salome is west on First). Both GERS in FOOTPRINTS, primary NDN. Flagged split.
Chosen GERS `827ba0bb-056c-4ce1-93f5-f8d8ba6af8b5` v1, area 231.1 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-107.24506305, 34.11606920), never the NRHP point (-107.24490799999995, 34.11608470700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.9×13.0 m frame (u at -65.9°, front N), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 7.6 m / total 8.4 m from nomination form and photo proportion.
Gaps/inference: Chamfered corner simplified; collapsed NW corner not modelled as ruin. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

North facade fenestration at documented count/scale (10 narrow segmental-arch upper windows, 2 wide + 5 narrow lower) and east facade 6 lower/4 upper, all regular on the wall planes; chamfered NE corner entry as a diagonal door face with corner piers; large painted sign panel with letter-tick geometry and string course on the north wall; parapeted flat roof panelized. Remaining: split two-GERS footprint kept as one rectangle as instructed, NW collapse not modelled, lettering as ticks.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
