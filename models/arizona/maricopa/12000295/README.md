---
nrhp_ref: '12000295'
name: Moeur, Gov. Benjamin B., House
state: arizona
county: maricopa
city: Tempe
address: 34 E. 7th St.
gers_id: 98c5d030-d9e8-4043-bfa5-d88dfc4d95ed
overture_version: 1
status: finished
held_reason: null
lon: -111.93837596
lat: 33.42355536
eave_height_m: 6.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000295.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000295.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000295
sculpt: sculpt.py
anchor:
  lon: -111.93837596
  lat: 33.42355536
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ce16105a0ffc5bc0e3df675c38b640406ff7cd580ffc5bc0e16822c731b64040b80b282f0dfc5bc00ae8cfc831b64040e18ad5300dfc5bc030bf2e1e39b640401168fa360efc5bc09bff571d39b640401168fa360efc5bc0848f77fd38b64040c30fcea70efc5bc0efcfa0fc38b64040c30fcea70efc5bc0789f3e5d38b64040ce16105a0ffc5bc0e3df675c38b64040
  bbox:
  - -111.938437
  - 33.4233941
  - -111.9383047
  - 33.4236181
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12000295 — Moeur, Gov. Benjamin B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features), `stage-5.gltf` (fix round, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence
Western Colonial Box/bungalow, red brick veneer 1929, wood shingles, bellcast eaves, south veranda/porch, double-hung wood windows, brick chimney; rambling additions (Section 7). Footprint long N-S; modelled main south block + north rear wing within it. NPS Text+Photos fetched cache-first sequentially to cache-az8-4
(Photos placeholder for recent listings, photos embedded in Text; old-listing
Photos PDFs rendered and viewed where noted). Mapillary not used: NPS
text/photos sufficient, or substitute GetAsset text cited above.

## Match decision
Chosen GERS `98c5d030-d9e8-4043-bfa5-d88dfc4d95ed` v1, score 56.1, dist 1.4 m,
area 292 m2, name Governor Benjamin B. Moeur House. score56.1 dist1.4 name Governor Benjamin B. Moeur House, margin29.3.
Anchor = footprint ring vertex-mean (-111.93837596, 33.42355536), never NRHP point [-111.93841241899997, 33.423381180000035].
Held/identity: identity confident by name; rear extent in footprint flagged.

## Model / stages / palette / heights
1. Footprint-rooted massing/roof per nomination (frame u at 0 deg).
2. Flat dark strip-panel openings (trim backing, sub-panels <=1.1 m) only on
   modelled wall planes, regular documented rhythm; no openings on every wall.
3. Documented palette/TEXTURE brick, bands/porch/dormers/chimneys attached and
   seated; flat roofs pale inset behind parapets; accent dark glass only.
Heights eave 6.2 m / total 8.4 m. Gaps/inference flagged above;
unseen elevations follow documented rhythm only where stated.
5. Fix round (stage-5 = candidate): ranges repositioned per evidence -- two-story main block at south/front end (v -15.4..-3.2) with south veranda and south door/windows exposed as exterior elevation, one-story rear wing north (v -3.2..6.5) filling footprint north strip; bellcast eave flare added. No GERS/footprint/anchor change.

## Judge reviews

# Judge — 12000295 (Maricopa, tranche az8-4)

Scores: 3/2.5/2.5/4/3.5 = 3.10
Verdict: HELD
Largest discrepancy: south veranda and main south openings are buried inside the rear wing modelled south of the main block, so the documented south front does not exist as an exterior elevation
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt. Evidence: cache-az8-4 nomination Section 7 text and photos (Photos PDF for old listings, photos embedded in Text for recent listings; GetAsset substitute labelled where used), README evidence/match/palette, sculpt.py build/openings, and front+opposite renders of candidate.gltf. Renderer ignores wall TEXTURE (walls read pale in render) and painter-sorts panelized walls, so materials are judged from sculpt.py palette/TEXTURE and bowtie shards are distinguished from opening geometry in code.

Critique: Red-brick TEXTURE/palette and wood-shingle hip roof over a two-story Colonial Box block are right, and model bbox 12.5x22.4m fits the long footprint (12.3x24.8m), but the north 2.7m strip of footprint is unmodelled and the one-story gabled wing is placed on the south/front side. The porch strip and south door/windows at v=-8 are internal to that wing; exterior openings are therefore only east two floors and west upper, with bowtie painter shards. Bellcast eaves are a plain band, chimney present, veranda columns/roof hidden inside the wing volume in front and opposite renders.

Regression/detail check: Regression/detail: opening rhythm regular where exterior; defining veranda/front is the failure, not ornament. No detached dormers/vigas. candidate==stage-3 hash verified.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Final scores: 3.5/3.5/3.5/4/3.5 = 3.60
Verdict: PASS
Largest discrepancy: bellcast eaves read as a flat protruding slab and rear-wing gable shows painter/pale-triangle shards; rambling additions simplified to main block plus north wing
footprintProblem: none

Critique: Stage-5 front render verifies two-story main block at south/front with exposed south veranda on posts, south door/windows as exterior elevation, and one-story rear wing filling the north footprint strip -- the buried-front failure is fixed. Regular double-hung strip panels on south/east/west and rear wing (rectangular in code), hip wood-shingle roof, brick TEXTURE/red palette (renderer ignores TEXTURE, walls pale in render; judged from README/sculpt.py), chimney seated. Model length fits long footprint.
Regression/detail check: vs stage-3 ranges repositioned per Section 7 south veranda, no complexity without evidence, opening rhythm regular; candidate==stage-5 hash verified.
