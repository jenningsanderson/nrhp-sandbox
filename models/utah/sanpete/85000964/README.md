---
nrhp_ref: '85000964'
name: Dorius, John, Jr., House
state: utah
county: sanpete
city: Ephraim
address: 46 W. 100 North
gers_id: 8bc9f39a-42cb-4c8e-a6e9-4e074a44490b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.5878856
lat: 39.36191377
eave_height_m: 7.2
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000964.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000964.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000964
anchor:
  lon: -111.5878856
  lat: 39.36191377
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000373465a79fe55bc05417957950ae43400eccc0b79fe55bc0a04c481053ae434056c675429ee55bc011c0722953ae4340c11da8539ee55bc069a3df6355ae4340499f56d19fe55bc0f82fb54a55ae43407923f3c89fe55bc09a5bc6f253ae4340485167eea1e55bc0586c38d153ae4340bf9b6ed9a1e55bc0e3a36a6050ae4340373465a79fe55bc05417957950ae4340
  bbox:
  - -111.5880085
  - 39.3618279
  - -111.5877844
  - 39.3619809
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000964 — Dorius, John, Jr., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1897 Queen Anne 2-story brick, square pyramidal-roof main block, projecting gabled west bay + hipped east bay, 2-story wrap-around porch anchored by conical-roof tower, turned posts/balusters, spindled friezes/brackets, enriched pediment with date, fishscale front gable, cutout bargeboards, elliptical arch, bracketed cornice, cupola with steep octagonal roof + finials. Photo p.1 viewed.

## Match decision

Score 38.4, 1.6 m, 193 m2, margin 15.8; accepted.
Anchor = footprint ring vertex-mean (-111.5878856, 39.36191377),
never the NRHP point [-111.58785511399998, 39.36182697500004]. Footprint 193.2 m2,
dist 1.6 m, score 38.4, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 7.2 m, total 12.6 m scaled from Section 7/photos
vs footprint; Overture height 5.53591251373291 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Wrap porch completed (2nd tier north + rails/spindles), conical tower enlarged/raised, cupola finials, hipped east bay added to match gabled west bay, fishscale-gable bracket band + enriched pediment; planar openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 85000964 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: 2-story wrap porch, conical tower, cupola, projecting gabled/hipped bays and fishscale gable largely missing; plain red box under pyramid roof
footprintProblem: none
Fix instructions: Build wrap porch anchored by conical tower, cupola+finials, west/east bays, enriched pediment, turned posts/spindles

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Wrap porch lower tier solid cream infill, not open turned posts; gabled/hipped bays and fishscale gable weak
footprintProblem: none
Regression check: Conical tower/cupola/porch added vs stage-3 plain box; solid porch infill is readability regression
Justification: Queen Anne brick massing/tower/cupola now identifiable vs photo, porch/bay execution below bar. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
