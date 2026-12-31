---
nrhp_ref: '66000191'
name: San Xavier del Bac
state: arizona
county: pima
city: Tucson
address: 9 mi. S of Tucson via Mission Rd.
gers_id: 12f6c270-81f4-4c2b-941d-bb45080e3855
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; merged mission-complex footprint shrunk to church, identity_held
  for exact church sub-footprint
lon: -111.0078476
lat: 32.1072117
eave_height_m: 11
total_height_m: 22
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000191.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000191.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000191
sculpt: sculpt.py
anchor:
  lon: -111.0078476
  lat: 32.1072117
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002800000045cbcbab84c05bc0fdd41d30b40d40406312899d84c05bc04cee66fcb10d40401cdf28c382c05bc040e48810b20d4040063065e080c05bc075c93846b20d40405f4ab8eb80c05bc0288815c9b20d40401212691b7fc05bc0ce84cbcfb20d40405641b1ba7ac05bc0043c69e1b20d40400f643db57ac05bc0cd08cac8b40d4040506ad4e87ac05bc0210725ccb40d404080ee70e07ac05bc026f26e76b50d40403e16ecd07ac05bc096e99788b70d4040ce041e7379c05bc043194fa9b70d4040e0a0bdfa78c05bc0d2d336b4b70d4040ce63def478c05bc0e11813acbb0d40408cca3ca87ac05bc04d593cabbb0d4040e5b67d8f7ac05bc02ac01ce2c40d4040c6f3be967cc05bc0a1aeff84c40d4040976f229f7cc05bc02ef2a1fabd0d40405bca9ea97cc05bc0d9f80269b50d4040182e61237fc05bc0fc72c174b50d404083de1b4380c05bc00eb0a07ab50d40400cab1d6a80c05bc07542435abe0d4040f496619280c05bc08a6c3189c40d40402c4f7ba587c05bc0f522241cc40d4040f04dd36787c05bc0e893cb35bb0d40400f11926085c05bc0ac055152bb0d4040e5bff68285c05bc026570cb2c00d40404d970f5281c05bc09d2b4a09c10d40408209922d81c05bc0ed7e15e0bb0d4040f8a6e9b383c05bc0c4d155babb0d40409987a7b283c05bc0cbae6affb90d4040daa1abbe84c05bc04227840eba0d40404be7c3b384c05bc0605ad427b90d4040fdeabb6c85c05bc018665710b90d4040e591e45e85c05bc0c6257d10b80d40406f4a79ad84c05bc00d1afa27b80d404098c926af84c05bc00d068d4fb70d404010bba58b83c05bc08a839554b70d40400483b57b83c05bc068435953b40d404045cbcbab84c05bc0fdd41d30b40d4040
  bbox:
  - -111.0082792
  - 32.1069942
  - -111.0073826
  - 32.1075709
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; merged mission-complex footprint shrunk to church, identity_held
    for exact church sub-footprint
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 66000191 — San Xavier del Bac

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Latin-cross burned-adobe church, white stucco walls, curved/voluted parapet, two huge octagonal towers framing red-orange brick portal (left snail dome+lantern, right incomplete), flying buttresses to corner piers, central dome 53ft over crossing on octagonal drum with quatrefoil windows, shallower domes over nave/transept/apse, arched wooden doors, shell-motif choir window, wooden balcony over doors. Evidence quality: NPS Text Section 7 read; Photos PDF fetched to cache-az7-3. Mapillary not used.

## Match decision

Chosen GERS `12f6c270-81f4-4c2b-941d-bb45080e3855` v2, score 52.6, dist 37.9 m, area 2500.1 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name 'Mission San Xavier del Bac'.
Identity: name-sim 0.82 'Mission San Xavier del Bac', polygon-overlap 1.00; complex footprint shrunk to church.
Anchor = footprint ring vertex-mean (-111.0078476, 32.1072117), never the NRHP point [-111.00698238225152, 32.10717193264226].

## Model / stages / palette / heights

1. Massing: footprint-rooted 38.2×50.7 m modelled block (shrink 0.6/0.6 of footprint bbox where merged/oversize), u at -90°, front +v.
2. Openings/features: panelized dark-glass openings on modelled walls per evidence; porches attached/legible; no unevidenced chimneys/dormers/signage.
3. Refinement: documented defining features, bands/parapets, palette wall [0.94, 0.92, 0.88, 1] roof [0.78, 0.74, 0.66, 1] accent [0.32, 0.17, 0.11, 1] (stucco); flat roofs pale behind parapets where applicable.

5. Fix round (stage 5): Latin-cross plan (nave/transept/apse ranges, rounded apse) replacing the solid slab; crossing dome on octagonal drum at the crossing with quatrefoil lights, shallow domes over nave/transept/apse; voluted stepped parapet, smaller red-orange brick portal (roof material; accent now dark glass only), flying buttresses with sloped struts; openings moved onto nave/transept/apse walls; panelized walls, flat arch panels. Saved `rounds/stage-5.gltf` (= candidate). Regression vs stage 3: no complexity without evidence, no evidenced feature deleted; identity/footprint/anchor unchanged.

Heights eave 11 m / total 22 m from nomination/photo proportion. Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 66000191 San Xavier del Bac (Pima County, tranche az7-3)

Independent judge (did not sculpt this building). Compared candidate.gltf renders (fixed isometric + opposite elevation) against nomination Section 7 text and Photos/inventory sheets in cache-az7-3, and sculpt.py/README palette and match notes. Renderer ignores wall texture; materials scored from sculpt.py wall/roof/trim/accent palette. Ship-everything: verdict records quality, model ships regardless.

Scores: 2.5/2/3/3.5/2 = 2.6
Verdict: HELD
Largest discrepancy: solid rectangular block instead of Latin-cross church; crossing dome displaced toward rear and shallow nave/transept/apse domes absent
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
- Evidence (Text Sec.7 + Photos): Latin-cross burned-adobe/white-stucco church, voluted parapet, twin octagonal towers (left snail dome+lantern, right incomplete) framing red-orange brick portal, flying buttresses, central dome 53 ft on octagonal drum with quatrefoil windows, shallower domes over nave/transept/apse, shell choir window, balcony.
- Render front+opposite: two overlapping full-width wall rectangles make a solid 38.2x50.7 m slab, not a cruciform plan; flat pale roof plane dominates. Towers/portal/balcony are legible and correctly asymmetric, but portal is an oversized flat brown panel, buttresses are only front corner piers (no flying arches), no voluted parapet or shallow domes, drum has no quatrefoil openings.
- Openings: arched dark-glass rhythm is regular but front windows duplicate behind towers/portal panel and side/back arches sit on the rectangular slab walls, not transept/apse walls; panelization shards/bowtie glazing visible. No unevidenced chimney/dormer/signage.
- Materials/palette from sculpt.py: white stucco wall, pale roof, red-brown accent portal read correctly (renderer ignores wall texture). Footprint: merged mission-complex footprint shrunk 0.6/0.6, exact church sub-footprint identity_held, so fit capped at 2.

## Regression / detail check
- Openings checked against modelled walls, not bounding box; floating bbox-edge openings noted above where present. Window regularity/bay rhythm checked; panelization shards/bowtie glazing noted where visible.
- Porch/tower/dome/chimney/dormer/signage checked against evidence: no unevidenced signage; unevidenced or missing chimneys/dormers and detached/floating elements noted above. Cross-gable/hip forms checked for collapse; defining features and silhouette details (finials, pediments, ventilators, parapets) checked against text/photos.
- Flat roofs, where present, are pale slabs inset behind parapets; dark glass accent checked, and accent-material bands/chimneys/foundations that render as black bands/blocks flagged above. No black bands other than those flagged.

## Re-judge (stage 5, separate from sculptor/judge/fixer)

Independent re-judge compared candidate.gltf (= rounds/stage-5.gltf, verified identical) front + opposite renders against nomination Section 7/photos in cache-az7-3 (Fort Lowell texts not digitized where noted), README/sculpt.py palette, and stage-3 for regression. Renderer ignores wall texture; materials/openings scored from sculpt.py/README too, residual painter-sort shards distinguished from geometry. Pass bar mean>=3.5, none<3, footprint>=3; identity/footprint caps honest and unchanged.

Final scores: 3.5/3/3.5/3.5/2 = 3.1
Verdict: HELD
Largest discrepancy: merged mission-complex footprint shrunk 0.6/0.6 with exact church sub-footprint identity_held; portal still an oversized flat red-orange panel and right tower reads detached
footprintProblem: merged

Score order: massing/openings/features/materials/footprint.

Critique: Latin-cross plan now legible front+opposite: nave/transept/rounded apse ranges replace the solid slab, crossing dome on octagonal drum at the crossing, shallow nave/transept/apse domes, stepped/voluted parapet, flying-buttress struts, asymmetric twin towers. Openings are flat arch strip panels on nave/transept/apse walls only, accent dark glass only, portal in roof material; residual black shards on portal/glazing are painter-sort strip artifacts, not geometry (checked sculpt.py). White stucco/pale roof/red-orange portal palette matches evidence (renderer ignores wall texture). Footprint cap unchanged.

Regression / detail check: vs stage-3: slab-to-cruciform is a major evidenced improvement, no evidenced feature deleted; window rhythm regular, no unevidenced chimney/dormer/signage; silhouette (snail dome vs incomplete tower, lantern) checked against photos.
