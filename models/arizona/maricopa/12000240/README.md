---
nrhp_ref: '12000240'
name: Alston, Dr. Lucius Charles, House
state: arizona
county: maricopa
city: Mesa
address: 453 N. Pima St.
gers_id: 3764c431-eae7-40d7-bb88-082aaa1fef53
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.83036175
lat: 33.423751
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000240.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000240.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000240
sculpt: sculpt.py
anchor:
  lon: -111.83036175
  lat: 33.423751
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000a9dd7d825f55bc0edf1423a3cb64040d0d2156c23f55bc08ee9094b3cb64040a04e797423f55bc0c8b3cbb73eb64040f35a09dd25f55bc027bc04a73eb640400a9dd7d825f55bc0edf1423a3cb64040
  bbox:
  - -111.830436
  - 33.423713
  - -111.830287
  - 33.423789
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12000240 — Alston, Dr. Lucius Charles, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features), `stage-5.gltf` (fix round, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence
1920s Late Craftsman bungalow, painted stucco, wood-shingle medium gables, large deep front porch on stucco/concrete columns with full-width arch, 1940s second-story addition, French casements (Section 7). Front east to Pima St inferred from address. NPS Text+Photos fetched cache-first sequentially to cache-az8-4
(Photos placeholder for recent listings, photos embedded in Text; old-listing
Photos PDFs rendered and viewed where noted). Mapillary not used: NPS
text/photos sufficient, or substitute GetAsset text cited above.

## Match decision
Chosen GERS `3764c431-eae7-40d7-bb88-082aaa1fef53` v2, score 31.0, dist 9.0 m,
area 112 m2, name None. nearest 9.0m score31, assumptive road/address.
Anchor = footprint ring vertex-mean (-111.83036175, 33.42375100), never NRHP point [-111.83053293299997, 33.423789887000055].
Held/identity: identity_held assumptive nearest<=25m; porch within footprint.

## Model / stages / palette / heights
1. Footprint-rooted massing/roof per nomination (frame u at 0 deg).
2. Flat dark strip-panel openings (trim backing, sub-panels <=1.1 m) only on
   modelled wall planes, regular documented rhythm; no openings on every wall.
3. Documented palette/TEXTURE stucco, bands/porch/dormers/chimneys attached and
   seated; flat roofs pale inset behind parapets; accent dark glass only.
Heights eave 3.6 m / total 6.2 m. Gaps/inference flagged above;
unseen elevations follow documented rhythm only where stated.
5. Fix round (stage-5 = candidate): porch thin posts + slab arch replaced by four chunky stucco piers with caps/bases carrying a segmented full-width shallow arch (springing 2.12 m, crown 2.90 m), side beams, rails between piers; second-story addition seated into main roof. Identity cap remains: assumptive nearest (score 31, 9.0 m), no GERS/footprint/anchor change.

## Judge reviews

# Judge — 12000240 (Maricopa, tranche az8-4)

Scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: assumptive nearest identity (score 31, 9.0m, no name) caps footprint fit; deep front porch reads as thin posts with a slab arch band, not stucco/concrete piers with a full-width arch
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt. Evidence: cache-az8-4 nomination Section 7 text and photos (Photos PDF for old listings, photos embedded in Text for recent listings; GetAsset substitute labelled where used), README evidence/match/palette, sculpt.py build/openings, and front+opposite renders of candidate.gltf. Renderer ignores wall TEXTURE (walls read pale in render) and painter-sorts panelized walls, so materials are judged from sculpt.py palette/TEXTURE and bowtie shards are distinguished from opening geometry in code.

Critique: Craftsman bungalow massing is plausible: medium gable, 1940s second-story gabled addition intersecting the main roof, deep east porch within the footprint (model 13.8x8.6m vs footprint 13.8x8.4m). French-casement strip panels are regular on east/south/north and upper east, west is sparse; bowtie shards in render are painter interleaving of flat dark panels, openings in sculpt.py are rectangular. Painted-stucco TEXTURE, tan wall and brown shingle roof palette are documented; accent is dark glass only. Porch columns are thin cylinders and the arch is a flat wall slab at the porch head, chimney seated on the rear slope; second-story roof intersection produces roof shards in both views.

Regression/detail check: Regression/detail: bay rhythm regular, no complexity without evidence; identity cap applied to footprint score, so geometry alone cannot pass it. candidate==stage-3 hash verified.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Final scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: assumptive nearest identity (score 31, 9.0m, no name) caps footprint fit at 3; invented chimney contradicts Section 7 (no fireplace) and second-story addition is gabled vs documented hip roof
footprintProblem: none

Critique: Stage-5 front/opposite renders verify four chunky stucco piers with caps/bases, segmented full-width shallow arch (springing 2.12m, crown 2.90m in sculpt.py), side beams and rails replacing thin posts/slab band; arch reads dentil-segmented in painter render but geometry follows the curve. Medium gable, deep east porch within footprint, regular French-casement strip panels (rectangular in code; bowties are painter interleaving), painted-stucco TEXTURE/tan wall/brown shingle palette (renderer ignores TEXTURE, judged from README/sculpt.py). Chimney on rear slope is undocumented/invented and roof intersections still shard.
Regression/detail check: vs stage-3 porch identity improved with no bay-rhythm regression or added ornament beyond evidence except the pre-existing chimney; candidate==stage-5 hash verified. Identity cap honest, mean below pass bar.
