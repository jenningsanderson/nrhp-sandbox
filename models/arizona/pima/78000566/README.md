---
nrhp_ref: '78000566'
name: Pima County Courthouse
state: arizona
county: pima
city: Tucson
address: 115 N. Church St.
gers_id: 8a57c11f-8be3-4195-a57f-1c6a3448d097
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.97309872
lat: 32.22310605
eave_height_m: 9.5
total_height_m: 30.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000566.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000566.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000566
sculpt: sculpt.py
anchor:
  lon: -110.97309872
  lat: 32.22310605
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000020000001c000000492a53cc41be5bc09560167f801c404061832ada41be5bc01d7233dc801c40404f571c7343be5bc000d8ca958b1c40404ee152df43be5bc0dc2ffa658b1c404048c2be9d44be5bc0334fae29901c40406049a8cf44be5bc04a2f206a911c4040006f810445be5bc02c8606bd921c4040c4af58c345be5bc0d6a31584971c40401208855245be5bc0b88a6ab6971c40409587e01346be5bc06ee0698d9c1c40407bf486fb48be5bc0c84510429b1c404010f9783249be5bc0ec91bc299b1c40405116197849be5bc0a4f32be79c1c40405dd83ff449be5bc0458fceaf9c1c404021bdf26a4abe5bc0a469f57a9c1c40404be07b244abe5bc0460bd0b69a1c404081ae22484abe5bc03ad3dfa69a1c4040fc3960b24cbe5bc0f39ce392991c404080ab860e4bbe5bc06f9ba9108f1c404009336dff4abe5bc06a0c84ae8e1c4040d47bcfed4abe5bc01684f23e8e1c4040348a405049be5bc02870a1e1831c40406428829348be5bc024ab6c697f1c40406ae8555348be5bc0606d31e47d1c404011ce024848be5bc049cf3ea07d1c40408e34023b48be5bc0a27664517d1c4040bb6f6bc141be5bc000451b36801c4040492a53cc41be5bc09560167f801c4040110000006a5e1fe747be5bc07ee5417a8a1c40402e5adb6f48be5bc0883fd4c78d1c40400a534abe48be5bc0694e03ab8f1c4040528ce20b49be5bc0629f008a911c4040990a968f49be5bc013c836ba941c4040a58dd94848be5bc00143a044951c40401172deff47be5bc0ae725765951c40400b11cbc147be5bc072e4dc81951c404035dbcb6c46be5bc0bf95911f961c4040533c2eaa45be5bc05c9a1194911c4040cb86359545be5bc027593d16911c4040f4eed98445be5bc0cecbbcb0901c40409bee2bc544be5bc09521d8028c1c40406b1f3c2446be5bc08f368e588b1c40408fde156646be5bc04e4700378b1c4040b8b9e7af46be5bc0e3d8c4138b1c40406a5e1fe747be5bc07ee5417a8a1c4040
  bbox:
  - -110.9734312
  - 32.2225744
  - -110.9727634
  - 32.2235383
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000566 — Pima County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Spanish Colonial Revival: U-shaped, 2-story N/S wings + 3-story center, quadrangle arcade with bracketed beams, low-pitched red tile roof, plastered walls, churrigueresque entries, balconies, arcaded portales, blue/yellow/green tiled dome 32ft dia. on central tower 100ft total, octagonal tower base, carved parapet/finials, denticulated cornice, copper lantern+finial. Evidence quality: NPS Text Section 7 read; Photos PDF fetched to cache-az7-3. Mapillary not used.

## Match decision

Chosen GERS `8a57c11f-8be3-4195-a57f-1c6a3448d097` v3, score 83.8, dist 9.1 m, area 3126.6 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name 'Old Pima County Courthouse'.
Identity: name-sim 0.92 'Old Pima County Courthouse', dist9.1m, overlap1.00; REJECT newer 'Pima County Courthouse' 265m away; merged block shrunk.
Anchor = footprint ring vertex-mean (-110.97309872, 32.22310605), never the NRHP point [-110.97309964437653, 32.22316558915221].

## Model / stages / palette / heights

1. Massing: footprint-rooted 76.7×45.3 m modelled block (shrink 0.72/0.72 of footprint bbox where merged/oversize), u at -90°, front +v.
2. Openings/features: panelized dark-glass openings on modelled walls per evidence; porches attached/legible; no unevidenced chimneys/dormers/signage.
3. Refinement: documented defining features, bands/parapets, palette wall [0.9, 0.84, 0.72, 1] roof [0.62, 0.28, 0.18, 1] accent [0.12, 0.28, 0.45, 1] (stucco); flat roofs pale behind parapets where applicable.

5. Fix round (stage 5): U quadrangle made legible (deeper courtyard, per-range red-tile hips not swallowing it); front openings removed from the courtyard void to leg fronts/outer walls/courtyard upper tier; arcaded portales (slab, columns, arch panels) on three inner faces; blue-tiled dome modelled as a dome on a visible octagonal drum/tower with lantern and finials; churrigueresque entry surrounds; panelized walls, flat arch panels. Saved `rounds/stage-5.gltf` (= candidate). Regression vs stage 3: no complexity without evidence, no evidenced feature deleted; identity/footprint/anchor unchanged.

Heights eave 9.5 m / total 30.5 m from nomination/photo proportion. Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 78000566 Pima County Courthouse (Pima County, tranche az7-3)

Independent judge (did not sculpt this building). Compared candidate.gltf renders (fixed isometric + opposite elevation) against nomination Section 7 text and Photos/inventory sheets in cache-az7-3, and sculpt.py/README palette and match notes. Renderer ignores wall texture; materials scored from sculpt.py wall/roof/trim/accent palette. Ship-everything: verdict records quality, model ships regardless.

Scores: 2.5/2/3/3.5/2 = 2.6
Verdict: HELD
Largest discrepancy: U-quadrangle not legible: front openings float across courtyard void and tiled dome is a pointed blue cone on a buried tower
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
- Evidence: Spanish Colonial Revival U-plan, 2-story wings + 3-story center, quadrangle arcade/portales with bracketed beams, low red-tile roof, plaster walls, churrigueresque entries, balconies, blue/yellow/green tiled dome 32 ft dia. on 100-ft central tower, octagonal base, carved parapet/finials, denticulated cornice, copper lantern.
- Render front+opposite: red hip roofs, central tower/dome/lantern and finials legible in silhouette, but main hip roof swallows quadrangle; F-segment windows/door at t=.26/.5/.74 float across open courtyard, arcade is a slab on columns not arcaded portales, dome is a smooth pointed cone (accent blue) not hemispherical polychrome tile, entries/balconies/cornice detail absent. Bowtie arched glazing; no unevidenced chimney/dormer/signage.
- Materials: cream stucco/red tile/blue accent palette correct in sculpt.py. Footprint: named Old Pima County Courthouse but merged footprint shrunk 0.72/0.72, fit 2.

## Regression / detail check
- Openings checked against modelled walls, not bounding box; floating bbox-edge openings noted above where present. Window regularity/bay rhythm checked; panelization shards/bowtie glazing noted where visible.
- Porch/tower/dome/chimney/dormer/signage checked against evidence: no unevidenced signage; unevidenced or missing chimneys/dormers and detached/floating elements noted above. Cross-gable/hip forms checked for collapse; defining features and silhouette details (finials, pediments, ventilators, parapets) checked against text/photos.
- Flat roofs, where present, are pale slabs inset behind parapets; dark glass accent checked, and accent-material bands/chimneys/foundations that render as black bands/blocks flagged above. No black bands other than those flagged.

## Re-judge (stage 5, separate from sculptor/judge/fixer)

Independent re-judge compared candidate.gltf (= rounds/stage-5.gltf, verified identical) front + opposite renders against nomination Section 7/photos in cache-az7-3 (Fort Lowell texts not digitized where noted), README/sculpt.py palette, and stage-3 for regression. Renderer ignores wall texture; materials/openings scored from sculpt.py/README too, residual painter-sort shards distinguished from geometry. Pass bar mean>=3.5, none<3, footprint>=3; identity/footprint caps honest and unchanged.

Final scores: 3.5/3.5/3.5/3.5/2 = 3.2
Verdict: HELD
Largest discrepancy: merged footprint shrunk 0.72/0.72 to courthouse U caps footprint fit at 2; per-range tile hips still heavy triangular planes
footprintProblem: merged

Score order: massing/openings/features/materials/footprint.

Critique: U quadrangle now legible with deeper courtyard and per-range red-tile hips not swallowing it; front openings removed from courtyard void to leg fronts/outer walls/courtyard tier as flat arch strip panels; arcaded portales (slab, columns, arch panels) on three inner faces; blue-tiled dome now a dome on visible octagonal drum/tower with lantern/finials, churrigueresque entry surrounds present. Cream stucco/red tile palette correct, blue accent is the documented dome exception.

Regression / detail check: vs stage-3: courtyard-void openings, buried tower and pointed cone dome all fixed with evidenced features; openings regular, shards painter-sort; no unevidenced chimney/dormer/signage.
