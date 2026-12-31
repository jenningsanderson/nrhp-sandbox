---
nrhp_ref: '88001551'
name: Fitch Hall
state: new-mexico
county: socorro
city: Socorro
address: New Mexico Institute of Mining and Technology
gers_id: c32f7406-0462-4df5-8248-fb6c587da55c
overture_version: 2
status: finished
held_reason: null
lon: -106.9048687
lat: 34.06528238
eave_height_m: 7.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001551.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001551.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001551
sculpt: sculpt.py
anchor:
  lon: -106.9048687
  lat: 34.06528238
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c6579643e6b95ac0892d98535d0841401c5a0982ecb95ac0f43faf2e5d084140817e3a79ecb95ac097d35405590841402b7cc73ae6b95ac09701672959084140c6579643e6b95ac0892d98535d084140
  bbox:
  - -106.9050603
  - 34.0652167
  - -106.9046771
  - 34.0653481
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

# 88001551 — Fitch Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo northern facade viewed. 1937 Brittelle & Ginner dormitory, two-story symmetrical basement partially above ground, stuccoed masonry California Mission Revival, rectangular one-story entry porch centre main facade flat roof arched openings, low-pitched side-gable mission tile bracketed overhangs, curvilinear gables sides echoed over front entry behind porch, 8/8 windows.

## Match decision

Top candidate score 115 point-in name exact 494.5m2; accepted. Driscoll Hall rejected.
Chosen GERS `c32f7406-0462-4df5-8248-fb6c587da55c` v2, area 494.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-106.90486870, 34.06528238), never the NRHP point (-106.90472459799997, 34.065252170000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted 35.1×14.1 m frame (u at -179.2°, front N), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 7.2 m / total 9.2 m from nomination form and photo proportion.
Gaps/inference: Basement level as low window row. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Long veranda replaced by the documented central one-story flat-roof entry porch with arched openings and columns; curvilinear gables at both ends and echoed over the entry with a circular window; regular 8/8 windows both floors plus a basement row on front/back wall planes; bracketed eaves. Remaining: curvilinear profile stepped, basement partially above ground simplified.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
