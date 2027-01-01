---
nrhp_ref: '83003188'
name: Jensen, Hans C., House
state: utah
county: sanpete
city: Ephraim
address: 263 E. 100 South
gers_id: e2e8c956-3ed1-4be2-b7ab-535f9bbcc95b
overture_version: 1
status: finished
held_reason: null
identity_held: false
lon: -111.58032952
lat: 39.358542
eave_height_m: 4.2
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003188.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003188.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003188
anchor:
  lon: -111.58032952
  lat: 39.358542
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001648f54226e55bc073fd16f8e5ad43409fe6e44526e55bc02cfb647be3ad4340a16bbaf921e55bc09d407d70e3ad4340e32c36f721e55bc0e4422fede5ad43401648f54226e55bc073fd16f8e5ad4340
  bbox:
  - -111.580461
  - 39.3585034
  - -111.5801981
  - 39.3585806
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003188 — Jensen, Hans C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1.5-story limestone Type IIA pair-house, 2 rooms deep, coursed ashlar raised joints, cut/molded stone cornice, 3-bay facade, paired internal stove chimneys, later bungalow portico. Photo p.1 5-opening south facade + pedimented portico viewed.

## Match decision

Score 90 point-in 189 m2 margin 61.2; accepted, long trace = pair-house + depth.
Anchor = footprint ring vertex-mean (-111.58032952, 39.358542),
never the NRHP point [-111.58028315099995, 39.35857602900006]. Footprint 189.4 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.2 m, total 6.6 m scaled from Section 7/photos
vs footprint; Overture height None m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Re-rooted to house-only extent: 22.6 m trace inset to compact 14.5 m Type IIA block (not filled), central bungalow portico enlarged/full scale with pediment, 5-opening south facade retained as planar quads, paired stove chimneys, stone cornice band.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 83003188 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 2/2/2/4/2 = 2.40
Verdict: HELD
Largest discrepancy: 22.6m-long thin volume and tiny end portico contradict compact 1.5-story Type IIA facade with central bungalow portico in photo
footprintProblem: too-big
Fix instructions: Re-root to house-only extent (not long trace), center portico, 3-bay facade, paired stove chimneys, stone cornice

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Central bungalow portico pediment flattened; plan still long at 15.5m
footprintProblem: none
Regression check: Compacted from 22.6m stage-3 volume, openings regular; no regression
Justification: Limestone Type IIA facade, paired chimneys and central portico match photo/Section 7. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
