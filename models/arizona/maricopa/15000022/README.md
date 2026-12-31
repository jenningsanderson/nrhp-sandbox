---
nrhp_ref: '15000022'
name: Sun City DEVCO Model No.1
state: arizona
county: maricopa
city: Sun City
address: 10801 W. Oakmont Dr.
gers_id: 4c36ae71-b50d-4b4c-9a68-f351dc5b7053
overture_version: 1
status: finished
held_reason: null
lon: -112.2922075
lat: 33.60105875
eave_height_m: 3.1
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000022.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000022.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000022
sculpt: sculpt.py
anchor:
  lon: -112.2922075
  lat: 33.60105875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000927a4fe5b4125cc02d944c4eedcc40404c1c7920b2125cc0ce8b135fedcc40401c98dc28b2125cc06de7fba9f1cc404062f6b2edb4125cc09c6b98a1f1cc4040927a4fe5b4125cc02d944c4eedcc4040
  bbox:
  - -112.292293
  - 33.600992
  - -112.292122
  - 33.601125
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000022 — Sun City DEVCO Model No.1

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence
1959 DEVCO Model No.1 Kentworth Ranch, <1000sqft, rectangular, gable-on-hip roof long eaves, single carport under extended roofline, picture/diamond windows, board-and-batten/brick (Section 7; museum name in Overture). NPS Text+Photos fetched cache-first sequentially to cache-az8-4
(Photos placeholder for recent listings, photos embedded in Text; old-listing
Photos PDFs rendered and viewed where noted). Mapillary not used: NPS
text/photos sufficient, or substitute GetAsset text cited above.

## Match decision
Chosen GERS `4c36ae71-b50d-4b4c-9a68-f351dc5b7053` v1, score 90.0, dist 0.0 m,
area 228 m2, name Sun Cities Area Historical Society/Del Webb Sun Cities Museum. score90 point-in-footprint + museum name, margin64.5.
Anchor = footprint ring vertex-mean (-112.29220750, 33.60105875), never NRHP point [-112.29220232299997, 33.601056277000055].
Held/identity: identity confident; carport side inferred east.

## Model / stages / palette / heights
1. Footprint-rooted massing/roof per nomination (frame u at 0 deg).
2. Flat dark strip-panel openings (trim backing, sub-panels <=1.1 m) only on
   modelled wall planes, regular documented rhythm; no openings on every wall.
3. Documented palette/TEXTURE masonry, bands/porch/dormers/chimneys attached and
   seated; flat roofs pale inset behind parapets; accent dark glass only.
Heights eave 3.1 m / total 4.9 m. Gaps/inference flagged above;
unseen elevations follow documented rhythm only where stated.

## Judge reviews

# Judge — 15000022 (Maricopa, tranche az8-4)

Scores: 4/3.5/3.5/3/4.5 = 3.70
Verdict: PASS
Largest discrepancy: gable-on-hip roof reads as a flat slab in render and diamond-paned/board-and-batten detail is absent (TEXTURE=masonry); carport side is inferred east
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt. Evidence: cache-az8-4 nomination Section 7 text and photos (Photos PDF for old listings, photos embedded in Text for recent listings; GetAsset substitute labelled where used), README evidence/match/palette, sculpt.py build/openings, and front+opposite renders of candidate.gltf. Renderer ignores wall TEXTURE (walls read pale in render) and painter-sorts panelized walls, so materials are judged from sculpt.py palette/TEXTURE and bowtie shards are distinguished from opening geometry in code.

Critique: Single-story ranch rectangle under an extended hip roof with open east carport on corner columns and north porch matches DEVCO Model No.1 massing; model 16.0x12.9m inside footprint 15.9x14.7m, identity point-in-footprint with museum name. Picture-window strip panels are regular north/south/west, east carport elevation appropriately open/sparse; bowtie shards are renderer panel interleaving. Wall/roof palette is plausible ranch tan/brown but masonry texture does not document board-and-batten/brick, scrolled fascia/pedimented porch entry absent, porch shed roof sits below the main hip with thin posts.

Regression/detail check: Regression/detail: no invented ornament, carport columns seated under roofline, no detached porch. candidate==stage-3 hash verified.
