---
nrhp_ref: 72000422
name: Royal Mausoleum
state: hawaii
county: Honolulu
city: Honolulu
address: "2261 Nuuanu Ave."
gers_id: 6df27754-5f0a-4853-a2dd-095ba41e1b8b
status: held
held_reason: "footprint 2x nomination; placement provisional"
footprint_problem: too-big
lon: -157.8473113125
lat: 21.3252298875
eave_height_m: 3.1
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000422.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000422.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000422
quality:
  verdict: HELD
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "footprint 2x nomination; placement provisional"
  review_status: "independent re-judge after stage-5 fix (rejudge-2.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.8473113125
  lat: 21.3252298875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture candidate tranche-3 (version 1)
  footprint_wkb_hex: 010300000001000000110000006b73ad071dbb63c0d0b3fe3b4753354030fc3b361dbb63c082864897485335408c97b89f1dbb63c0248a7f8e4553354068efe76f1dbb63c0a23bd22a44533540c48a64d91dbb63c068b9c72d41533540154db1b41dbb63c092c8e30e40533540b24d85d31dbb63c06935c9343f533540d66b1f971dbb63c087269a513d5335401e1b81781dbb63c0abb4c5353e533540cdfc0f551dbb63c0cfbef2203d533540716193eb1cbb63c086be05234053354003e55bc41cbb63c08c5363f83e533540b36ac6581cbb63c03244a91842533540b6a6d4801cbb63c02baf4b4343533540420ea5511cbb63c03685df9744533540d069ccda1cbb63c05e0c8a8b485335406b73ad071dbb63c0d0b3fe3b47533540
  bbox: [-157.8473937, 21.3251515, -157.8472069, 21.3253264]
publishable: false
---

# 72000422 - Royal Mausoleum

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with nomination evidence. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here. Quality verdict
PENDING-JUDGE, status held pending independent judge.

## Evidence

Gothic Revival latin-cross mausoleum (1863-65), nomination 27'9in x 34'3in, cut coral walls (1904 light stucco scored as mortar joints), corner/mid-wall buttresses, steep gable roof originally English slate with bronzed/gilded crosses, peaked-arch entrance with cast-iron double gates in long arm, circular window in entrance gable, two arched gothic windows in each gable with rose-coloured glass (1904). Photos viewed: entrance gable with cross, circular window, flanking lancets and steps; interior groined wood trusses and gothic openings (B/W). Nomination Text and Photos PDFs digitized (cache-first fetch,
2026-12-30); description read and photo pages rendered/viewed as noted.

## Match decision

Score 90 point-in-footprint, unnamed candidate 6df27754, area 222.8 m2, h8, cross-shaped outline in UV frame (u NE long arm 20.0 m, v NW transept 15.5 m). Footprint is ~2x nomination dimensions (10.4x8.5 m), likely including terrace/attached elements; modelled cross to footprint and flagged oversize rather than forcing nomination size off-footprint.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py `massing`).
2. Openings/features: documented doors/windows/lanai/balcony features (`openings`).
3. Materials/refinement: bands, columns/piers, steps, palette (`materials`).

## Palette / heights

Eave 4.6 m, total 8.2 m. Wall [0.86, 0.83, 0.76, 1], roof [0.38, 0.4, 0.42, 1],
accent [0.14, 0.14, 0.15, 1], texture stone (evidence in sculpt.py/README).

## Gaps

Footprint oversize vs nomination dims unresolved. Slate roof colour assumed grey; stucco light tone per text. Cross finials simplified; gates modelled as dark arch.

## Stage 5 fix round (pending re-judge)

Prior independent judge: mean 3.30, HELD; largest discrepancy was the
footprint at roughly double the nomination dimensions, building the
otherwise faithful cross at the wrong scale/extent. Stage 5 rebuilds
the chapel at nomination scale (34'3" x 27'9" = 10.44 x 8.46 m; eave
3.1 m, total 5.9 m) centred on the footprint transept crossing
(u=3.45, v=0) so cross topology and anchor are preserved, with
FOOTPRINTS/GERS unchanged and the oversize footprint flagged
(suggested footprint problem: too-big) for coordinator rematch/trim;
placement at this scale is provisional. Also added from the entrance
photo/text: projecting gabled entrance porch with peaked-arch gates,
gate tracery bars, coat-of-arms disc in the gate tympanum, porch
circular window, lancets flanking the porch, large cross on the main
east gable face, stepped (three-tier) buttresses, and rose-tinted
glass via the accent colour (a compromise also used for the bronzed
crosses/gates). Regression pass: paired gothic windows and circular
windows regular per gable, crosses remain crosses (not spires), no
unevidenced ornament. No final verdict/score set here; pending
independent re-judge.
