---
nrhp_ref: '16000700'
name: Hilvert, Fred G., House
state: arizona
county: maricopa
city: Phoenix
address: 106 E. Country Club Dr.
gers_id: 0be989b4-09bb-4e47-859a-86d26e371c3c
overture_version: 2
status: finished
held_reason: null
lon: -112.05918717
lat: 33.48135767
eave_height_m: 6.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000700.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000700.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000700
sculpt: sculpt.py
anchor:
  lon: -112.05918717
  lat: 33.48135767
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e7c41edac7035cc08b4f01309ebd40402766bd18ca035cc08b4f01309ebd40403fa88b14ca035cc07e39b35da1bd4040399d64abcb035cc07e39b35da1bd4040215b96afcb035cc05ccb64389ebd4040cdcccccccc035cc05ccb64389ebd4040b58afed0cc035cc0813d26529abd4040706072a3c8035cc0b1c1c2499abd4040706072a3c8035cc076c3b64599bd404029ce5147c7035cc076c3b64599bd404041102043c7035cc003b4ad669dbd4040e7c41edac7035cc0d32f116f9dbd4040e7c41edac7035cc08b4f01309ebd4040
  bbox:
  - -112.059376
  - 33.48124
  - -112.059037
  - 33.481487
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000700 — Hilvert, Fred G., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence
1929 Mediterranean Revival Hilvert House, two-story irregular, low cross-hip ceramic tile wide eaves exposed rafters, cement plaster, multi-light casements, polygonal bay + Gothic cast-stone on south front 124ft, recessed entry (Section 7). NPS Text+Photos fetched cache-first sequentially to cache-az8-4
(Photos placeholder for recent listings, photos embedded in Text; old-listing
Photos PDFs rendered and viewed where noted). Mapillary not used: NPS
text/photos sufficient, or substitute GetAsset text cited above.

## Match decision
Chosen GERS `0be989b4-09bb-4e47-859a-86d26e371c3c` v2, score 90.0, dist 0.0 m,
area 527 m2, name None. score90 point-in margin67.
Anchor = footprint ring vertex-mean (-112.05918717, 33.48135767), never NRHP point [-112.05916599999995, 33.48136500000004].
Held/identity: identity confident; guest/garages noncontributing excluded.

## Model / stages / palette / heights
1. Footprint-rooted massing/roof per nomination (frame u at 0 deg).
2. Flat dark strip-panel openings (trim backing, sub-panels <=1.1 m) only on
   modelled wall planes, regular documented rhythm; no openings on every wall.
3. Documented palette/TEXTURE stucco, bands/porch/dormers/chimneys attached and
   seated; flat roofs pale inset behind parapets; accent dark glass only.
Heights eave 6.6 m / total 9.0 m. Gaps/inference flagged above;
unseen elevations follow documented rhythm only where stated.

## Judge reviews

# Judge — 16000700 (Maricopa, tranche az8-4)

Scores: 3.5/3.5/3.5/4/4 = 3.70
Verdict: PASS
Largest discrepancy: polygonal south bay is a trapezoid prism with a flat trim cap and east/west elevations are sparse; exposed rafter tails/Gothic cast-stone detail are simplified to arch panels
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt. Evidence: cache-az8-4 nomination Section 7 text and photos (Photos PDF for old listings, photos embedded in Text for recent listings; GetAsset substitute labelled where used), README evidence/match/palette, sculpt.py build/openings, and front+opposite renders of candidate.gltf. Renderer ignores wall TEXTURE (walls read pale in render) and painter-sorts panelized walls, so materials are judged from sculpt.py palette/TEXTURE and bowtie shards are distinguished from opening geometry in code.

Critique: Two-story irregular Mediterranean Revival massing with low cross-hipped ceramic-tile roofs, wide eave bands, cement-plaster stucco TEXTURE/cream palette and tile roof colour match Section 7; model bbox 31.5x27.3m equals footprint bbox. South front has regular multi-light arch strip panels, recessed arched entry and protruding bay; north rear upper openings only, east/west blank/sparse. Two chimneys seated on the main hip, bay opening attached to bay front, bowtie shards are renderer interleaving.

Regression/detail check: Regression/detail: openings regular, no invented ornament, porch/bay not detached. candidate==stage-3 hash verified.
