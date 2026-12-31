---
nrhp_ref: '75001172'
name: Bursum House
state: new-mexico
county: socorro
city: Socorro
address: 326 Church St.
gers_id: bcb87129-9cc3-4331-8afc-f57bddc05f3b
overture_version: 2
status: finished
held_reason: null
lon: -106.89681483
lat: 34.0555229
eave_height_m: 6.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001172.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001172.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001172
sculpt: sculpt.py
anchor:
  lon: -106.89681483
  lat: 34.0555229
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000026ab22dc64b95ac0b5ff5c8f1d074140601624c767b95ac07410cf6d1d074140a1c096b267b95ac0ed3e6c8e180741407317bc4365b95ac01df11aaa18074140baf42f4965b95ac0584b4bf619074140673e8cb564b95ac0ff4701fd19074140d89aadbc64b95ac0392c68b51b0741402c3de47764b95ac08d2ac3b81b074140731a587d64b95ac0687cba151d07414032cc09da64b95ac080be88111d07414026ab22dc64b95ac0b5ff5c8f1d074140
  bbox:
  - -106.8969591
  - 34.0554369
  - -106.8967571
  - 34.0555896
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001172 — Bursum House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo NE corner viewed. 1887 Eastlake brick, main two-story rectangular, one-story kitchen/porch rear, east wall two-story bay, veranda across front with shed roof + twin secondary gables, steeply pitched roof centre cross gables, copper-plated steel roofing, elaborate wood ornament/finials/filigree, nine turned veranda posts, 1/1 windows plain lintels/lugsills, twin front doors equidistant with stained-glass transoms, dark green doors/trim, white decoration.

## Match decision

Top candidate score 50.1, name 'Bursum House' exact, dist 14.9m, area 271.1m2; accepted. Chambon House candidate rejected (different house).
Chosen GERS `bcb87129-9cc3-4331-8afc-f57bddc05f3b` v2, area 271.1 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-106.89681483, 34.05552290), never the NRHP point (-106.89665599899996, 34.05568340900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.5×16.5 m frame (u at 1.6°, front S), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 6.4 m / total 10.0 m from nomination form and photo proportion.
Gaps/inference: East bay simplified; filigree not modelled. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Eastlake character restored: centre cross gable and twin secondary veranda gables with finials, nine-post veranda with rail and spindle frieze, twin equidistant front doors, two-story north bay, regular dark 1/1 windows on the main-block wall planes (no longer spread across the rear wing), and copper-green roof colour. Remaining: filigree simplified to frieze/rail geometry, east bay placement inferred from text.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
