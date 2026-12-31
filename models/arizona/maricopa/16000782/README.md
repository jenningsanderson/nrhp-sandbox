---
nrhp_ref: '16000782'
name: Cook, Neil and Louise, House
state: arizona
county: maricopa
city: Phoenix
address: 5725 North 20th Pl.
gers_id: 2394b27e-b0df-49ff-9b72-0e533fc3f027
overture_version: 2
status: finished
held_reason: null
lon: -112.03753856
lat: 33.52087398
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000782.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000782.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000782
sculpt: sculpt.py
anchor:
  lon: -112.03753856
  lat: 33.52087398
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000193fe83466025cc06d1ff296abc2404024b9574167025cc02a2a2c02adc240405a73918c66025cc0b9b0c975aec24040d7edfd5767025cc0d6671888afc2404054820f6f67025cc0477f1e59afc24040b93077d267025cc04d3c56dfafc240409512dd0e68025cc0417a2f63afc240401edfde3568025cc0e29f0898afc24040a18fe85468025cc0b2bf4758afc2404030bdfdb968025cc076bb03e1afc24040b2c68fe769025cc03cf14174adc2404025a24e2f67025cc0eb460ec7a9c24040fbc3e0ab67025cc003475dc6a8c24040d18cea1967025cc063693b01a8c2404007ff6cf566025cc0b6c3ba4ca8c24040efed4c5766025cc00aaea877a7c2404055713ed065025cc07a63528da8c24040fb84fde865025cc0279309aea8c2404020306a5265025cc0afb893e3a9c24040081cae7a65025cc0795d1a1aaac24040974c5f1965025cc06d3997e2aac240409c7cc4f965025cc04f626b11acc24040193fe83466025cc06d1ff296abc24040
  bbox:
  - -112.0377139
  - 33.5207357
  - -112.0374206
  - 33.5209924
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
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

# 16000782 — Cook, Neil and Louise, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence
1929 Spanish Colonial Revival Cook House single-story painted double-wythe brick, irregular, cross-gable + flat low-parapet roof, gable over recessed front porch thick wood columns, arched doorway, faces southwest (Section 7). Frame u=NE, front=-u. NPS Text+Photos fetched cache-first sequentially to cache-az8-4
(Photos placeholder for recent listings, photos embedded in Text; old-listing
Photos PDFs rendered and viewed where noted). Mapillary not used: NPS
text/photos sufficient, or substitute GetAsset text cited above.

## Match decision
Chosen GERS `2394b27e-b0df-49ff-9b72-0e533fc3f027` v2, score 90.0, dist 0.0 m,
area 336 m2, name None. score90 point-in margin61.8.
Anchor = footprint ring vertex-mean (-112.03753856, 33.52087398), never NRHP point [-112.03755299999995, 33.52089100000006].
Held/identity: identity confident; barn/garage excluded.

## Model / stages / palette / heights
1. Footprint-rooted massing/roof per nomination (frame u at 45 deg).
2. Flat dark strip-panel openings (trim backing, sub-panels <=1.1 m) only on
   modelled wall planes, regular documented rhythm; no openings on every wall.
3. Documented palette/TEXTURE brick, bands/porch/dormers/chimneys attached and
   seated; flat roofs pale inset behind parapets; accent dark glass only.
Heights eave 3.8 m / total 6.4 m. Gaps/inference flagged above;
unseen elevations follow documented rhythm only where stated.

## Judge reviews

# Judge — 16000782 (Maricopa, tranche az8-4)

Scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: front porch roof is a shed on thin posts rather than the documented clay-tile gable extending over the porch on thick wood columns; contributing citrus packing shed is excluded
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt. Evidence: cache-az8-4 nomination Section 7 text and photos (Photos PDF for old listings, photos embedded in Text for recent listings; GetAsset substitute labelled where used), README evidence/match/palette, sculpt.py build/openings, and front+opposite renders of candidate.gltf. Renderer ignores wall TEXTURE (walls read pale in render) and painter-sorts panelized walls, so materials are judged from sculpt.py palette/TEXTURE and bowtie shards are distinguished from opening geometry in code.

Critique: Single-story irregular Spanish Colonial Revival plan at 45-degree frame (front southwest) with cross-gable main/rear blocks, flat low-parapet wing with pale inset roof, painted-brick TEXTURE/cream palette and tile-red gable roofs matches Section 7; model bbox inside footprint bbox in uv frame. Arched doorway and regular strip-panel windows west/south/east, north sparse; chimney and eave band present. Porch is attached at the west front but its form/columns understate the defining gabled porch.

Regression/detail check: Regression/detail: opening rhythm regular, flat roof pale inset behind parapet, no detached dormers/vigas. candidate==stage-3 hash verified.
