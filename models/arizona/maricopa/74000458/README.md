---
nrhp_ref: '74000458'
name: Hackett, Roy, House
state: arizona
county: maricopa
city: Tempe
address: 401 and 405 Maple St.
gers_id: ed9602ea-6159-4e66-b754-14ade15963db
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.94092767
lat: 33.42613933
eave_height_m: 7.0
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000458.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000458.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000458
sculpt: sculpt.py
anchor:
  lon: -111.94092767
  lat: 33.42613933
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f564fed137fc5bc0ad3594da8bb640407dcc07043afc5bc0ad3594da8bb640407dcc07043afc5bc0cb82893f8ab64040a9fb00a436fc5bc0cb82893f8ab64040a9fb00a436fc5bc09a9658198db64040f564fed137fc5bc09a9658198db64040f564fed137fc5bc0ad3594da8bb64040
  bbox:
  - -111.941041
  - 33.426094
  - -111.940835
  - 33.426181
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000458 — Hackett, Roy, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features), `stage-5.gltf` (fix round, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence
Hackett House: two red-brick buildings, two-story main house/bake shop approx 40x60ft + one-story former bakery 30x30ft attic, wood roofs metal-protected, upstairs porch/gallery north-west-south sleeping porch, decorative arches, parapet denticulation (Section 7 + Photos viewed). NPS Text+Photos fetched cache-first sequentially to cache-az8-4
(Photos placeholder for recent listings, photos embedded in Text; old-listing
Photos PDFs rendered and viewed where noted). Mapillary not used: NPS
text/photos sufficient, or substitute GetAsset text cited above.

## Match decision
Chosen GERS `ed9602ea-6159-4e66-b754-14ade15963db` v1, score 37.0, dist 3.0 m,
area 132 m2, name None. score37 dist3.0 margin2.9 thin.
Anchor = footprint ring vertex-mean (-111.94092767, 33.42613933), never NRHP point [-111.94102285999998, 33.42606719400004].
Held/identity: identity_held thin margin; both buildings in L footprint modelled.

## Model / stages / palette / heights
1. Footprint-rooted massing/roof per nomination (frame u at 0 deg).
2. Flat dark strip-panel openings (trim backing, sub-panels <=1.1 m) only on
   modelled wall planes, regular documented rhythm; no openings on every wall.
3. Documented palette/TEXTURE brick, bands/porch/dormers/chimneys attached and
   seated; flat roofs pale inset behind parapets; accent dark glass only.
Heights eave 7.0 m / total 7.7 m. Gaps/inference flagged above;
unseen elevations follow documented rhythm only where stated.
5. Fix round (stage-5 = candidate): both buildings at documented scale (main 40x60 ft = 12.2x18.3 m, bakery 30x30 ft = 9.1x9.1 m) centred on/around the too-small 132 m2 footprint honestly; upstairs gallery porches wrap outside main N/W/S on posts with decks/rails/shed roofs (was buried inside volumes); parapet denticulation east front; total height corrected 8.3->7.7 m to match model. Footprint-too-small/thin-margin cap remains; no GERS/footprint/anchor change.

## Judge reviews

# Judge — 74000458 (Maricopa, tranche az8-4)

Scores: 3/3/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: thin-margin footprint (132m2, margin 2.9) is far too small for the documented 40x60ft main house/bake shop plus 30x30ft bakery, and the upstairs gallery porches are buried inside the main/bakery volumes instead of wrapping outside on posts
footprintProblem: too-small

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt. Evidence: cache-az8-4 nomination Section 7 text and photos (Photos PDF for old listings, photos embedded in Text for recent listings; GetAsset substitute labelled where used), README evidence/match/palette, sculpt.py build/openings, and front+opposite renders of candidate.gltf. Renderer ignores wall TEXTURE (walls read pale in render) and painter-sorts panelized walls, so materials are judged from sculpt.py palette/TEXTURE and bowtie shards are distinguished from opening geometry in code.

Critique: Two red-brick blocks are attempted (two-story flat/parapet main, one-story gabled bakery) with brick TEXTURE/palette, pale flat roof inset, arch strip-panel openings and bands; model bbox 19.0x9.4m fits the footprint bbox but at roughly half the documented plan area. Gallery porch decks/roofs at upper level overlap the solid main and bakery rects, so the defining sleeping-porch gallery in the photo does not read as an exterior wrap; north elevation sparse, decorative arches/parapet denticulation absent, and candidate height 7.7m disagrees with README total 8.3m.

Regression/detail check: Regression/detail: openings regular where exterior; gallery burial and size/identity are the failures, no detached dormers. Thin-margin cap applied and footprint scored below it for size. candidate==stage-3 hash verified.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: footprint is far too small (132m2, thin margin 2.9) for documented buildings, so documented-scale model bbox 23.2x22.1m honestly exceeds it; gallery posts are upper-level only vs photo's tall porch posts
footprintProblem: too-small

Critique: Stage-5 front/opposite renders verify both buildings at documented scale (main 40x60ft=12.2x18.3m two-story, bakery 30x30ft=9.1x9.1m one-story gabled attic), upstairs gallery porches wrapping outside main N/W/S on posts with decks/rails/shed roofs (was buried inside volumes), parapet denticulation on east front, regular arch strip-panel openings (rectangular in code). Red-brick TEXTURE/palette judged from README/sculpt.py (renderer ignores TEXTURE, walls pale in render); height 7.7m in model/README (sculpt.py SPEC text still says 8.3m).
Regression/detail check: vs stage-3 gallery burial and half-scale plan fixed, opening rhythm regular, no detached dormers; candidate==stage-5 hash verified. Too-small/thin-margin cap honest, footprint below pass bar.
