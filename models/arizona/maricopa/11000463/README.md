---
nrhp_ref: '11000463'
name: Koontz, Kinter K.
state: arizona
county: maricopa
city: Phoenix
address: 7620 N. 7th St.
gers_id: e541c3dc-0faf-4a6e-9d8f-14ddb168d099
overture_version: 1
status: finished
held_reason: null
lon: -112.06484717
lat: 33.54852867
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000463.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000463.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000463
sculpt: sculpt.py
anchor:
  lon: -112.06484717
  lat: 33.54852867
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000092bfc5d427045cc0d8ef2ebc37c64040b63984e027045cc0ce3fb09932c6404082bc68d924045cc0da498e8532c6404035c3fccb24045cc048ed8f4138c64040ab9102b026045cc06c674e4d38c64040d410b0b126045cc031f378b537c6404092bfc5d427045cc0d8ef2ebc37c64040
  bbox:
  - -112.0649339
  - 33.5484168
  - -112.0647459
  - 33.5485932
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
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

# 11000463 — Koontz, Kinter K.

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence
1929 two-story Mediterranean Revival, stucco brick, irregular plan, low cross-hipped clay-tile roof on two-story block, gable/flat/shed one-story wings, exposed eaves, recessed multi-light wood casements, fronts east on 7th St (Section 7 read; Photos placeholder, photos in Text). NPS Text+Photos fetched cache-first sequentially to cache-az8-4
(Photos placeholder for recent listings, photos embedded in Text; old-listing
Photos PDFs rendered and viewed where noted). Mapillary not used: NPS
text/photos sufficient, or substitute GetAsset text cited above.

## Match decision
Chosen GERS `e541c3dc-0faf-4a6e-9d8f-14ddb168d099` v1, score 90.0, dist 0.0 m,
area 319 m2, name None. score 90 point-in-footprint, margin 72.8.
Anchor = footprint ring vertex-mean (-112.06484717, 33.54852867), never NRHP point [-112.06491605799994, 33.54847397700007].
Held/identity: identity confident; guesthouse/pool noncontributing not modelled.

## Model / stages / palette / heights
1. Footprint-rooted massing/roof per nomination (frame u at 0 deg).
2. Flat dark strip-panel openings (trim backing, sub-panels <=1.1 m) only on
   modelled wall planes, regular documented rhythm; no openings on every wall.
3. Documented palette/TEXTURE stucco, bands/porch/dormers/chimneys attached and
   seated; flat roofs pale inset behind parapets; accent dark glass only.
Heights eave 6.4 m / total 8.6 m. Gaps/inference flagged above;
unseen elevations follow documented rhythm only where stated.

## Judge reviews

# Judge — 11000463 (Maricopa, tranche az8-4)

Scores: 3.5/3/3/4/4 = 3.50
Verdict: PASS
Largest discrepancy: east porch is buried inside the one-story east shed wing, so the recessed arched entry does not read; only one of the documented chimneys is modelled
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt. Evidence: cache-az8-4 nomination Section 7 text and photos (Photos PDF for old listings, photos embedded in Text for recent listings; GetAsset substitute labelled where used), README evidence/match/palette, sculpt.py build/openings, and front+opposite renders of candidate.gltf. Renderer ignores wall TEXTURE (walls read pale in render) and painter-sorts panelized walls, so materials are judged from sculpt.py palette/TEXTURE and bowtie shards are distinguished from opening geometry in code.

Critique: Two-story cross-hipped clay-tile main block with gabled south and shed east one-story wings matches the Mediterranean Revival massing and irregular plan; model bbox 17.6x19.7m sits inside the 17.4x19.5m footprint bbox (roof overhang). East upper casements and south/north openings are regular strip panels with trim backing and dark-glass accent, but west elevation is sparse/blank and several openings show bowtie painter shards where flat panels interleave panelized walls in the renderer (geometry offset is in sculpt.py, not a bowtie opening). Stucco TEXTURE with cream wall [0.88,0.82,0.72] and tile roof [0.62,0.34,0.24] is right; renderer ignores texture so walls read pale. Band/eave and chimney present, but tall south-wing and north chimneys and paired-arch entry/fanlights are simplified to one chimney and an arch panel behind the buried porch columns/shed roof.

Regression/detail check: Regression/detail: openings regular, no invented ornament/signage; porch/dormer detachment is the buried-porch overlap above, no detached vigas; roof planes intersect cleanly apart from painter shards. candidate.gltf hash equals rounds/stage-3.gltf, so script==candidate as shipped.
