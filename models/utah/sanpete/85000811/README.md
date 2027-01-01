---
nrhp_ref: '85000811'
name: Sanpete County Courthouse
state: utah
county: sanpete
city: Manti
address: 160 N. Main St.
gers_id: cb350722-fe91-4bea-a7a8-be7679fc0090
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.63615568
lat: 39.26790265
eave_height_m: 9.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000811.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000811.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000811
anchor:
  lon: -111.63615568
  lat: 39.26790265
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d0000005305a392bae85bc04913ef004fa24340cfa44dd5bde85bc090076c184fa24340401878eebde85bc04d6551d845a243408f37f92dbae85bc0b37279bd45a2434006820019bae85bc02601c5234ca24340f530b43ab9e85bc080040f1d4ca24340f530b43ab9e85bc04534153d4ba24340e3df675cb8e85bc033f735374ba24340b45bcb64b8e85bc0ecdade6e49a24340f67ea31db7e85bc0879fa46549a24340de3cd521b7e85bc07c9bfeec47a243403e7958a8b5e85bc082a0ede247a2434056bb26a4b5e85bc016b6b0b849a24340037b4ca4b4e85bc06fb9fab149a243408c3045b9b4e85bc0cc64935742a24340992cee3fb2e85bc097adf54542a24340e0f25833b2e85bc08ff8bab145a24340821e6adbb0e85bc095fda9a745a24340f96871c6b0e85bc0975a4af14ca2434069a85148b2e85bc0261532fc4ca2434081ea1f44b2e85bc0eaae91c94ea2434062838593b4e85bc01f662fdb4ea2434032ffe89bb4e85bc0d344e91c4da24340670c7382b6e85bc0203e552a4da2434097900f7ab6e85bc0f51494fd4ea24340906b43c5b8e85bc0960c5b0e4fa24340782975c9b8e85bc04f7a3ab24da243403bc3d496bae85bc09d73a6bf4da243405305a392bae85bc04913ef004fa24340
  bbox:
  - -111.6365925
  - 39.2676475
  - -111.6357895
  - 39.2680388
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000811 — Sanpete County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1935-37 Sanpete County Courthouse, PWA Moderne: tripartite, large 2-story central block flanked by smaller 2-story wings, flat roof, squared corners, smooth oolite limestone, narrow vertical window panels central block, horizontal openings wings, geometric muntins, floral carving, entrance lanterns. Photo p.1 viewed.

## Match decision

Named candidate score 114.5 point-in 1743 m2 margin 101; accepted, model tripartite building inset in oversize trace, not filled.
Anchor = footprint ring vertex-mean (-111.63615568, 39.26790265),
never the NRHP point [-111.63645423299994, 39.26794789400003]. Footprint 1742.7 m2,
dist 0.0 m, score 114.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Sanpete County Court House. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 9.2 m, total 10.0 m scaled from Section 7/photos
vs footprint; Overture height 6.761110305786133 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Inset from 1743 m2/63.7 m merged trace to documented tripartite courthouse extent (~46 m, not filled), tall narrow central vertical window panels, horizontal wing openings retained, stepped parapets per block, entrance lanterns enlarged, floral-carving band; planar openings, subdivided flat roofs (no holes).

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 85000811 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Tripartite courthouse stretched to 63.7m in 1743m2 trace; central vertical window panels, entrance and stepped parapets sparse vs photo
footprintProblem: too-big
Fix instructions: Inset to documented tripartite extent, tall narrow central panels, horizontal wing openings, lanterns/carving, flat parapet

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Still 47.1m in 1743m2 trace; central vertical panels/entrance/stepped parapets sparse vs photo
footprintProblem: too-big
Regression check: Shrunk from 63.7m stage 3, tripartite panels regularized; no regression
Justification: PWA Moderne limestone tripartite courthouse identifiable, scale/detail below bar. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
