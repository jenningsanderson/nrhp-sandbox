---
nrhp_ref: '82004158'
name: Jensen, Frederick C., House
state: utah
county: sanpete
city: Mount Pleasant
address: 2nd West and 2nd South
gers_id: d65733b9-0389-4362-ab89-f8858f6ccfa1
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.45681242
lat: 39.54353663
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004158.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004158.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004158
anchor:
  lon: -111.45681242
  lat: 39.54353663
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002d93e1783edd5bc098141f9f90c54340643c4a253cdd5bc0159227a490c54340f9fb20263cdd5bc0b66f496991c5434071d696f03add5bc074aecd6b91c543409a5544f23add5bc043ae2f6d93c54340edc330163cdd5bc0856fab6a93c543404ce372173cdd5bc0aee820f994c543404bf1a77c3edd5bc0316b18f494c543402d93e1783edd5bc098141f9f90c54340
  bbox:
  - -111.4569389
  - 39.543476
  - -111.4567224
  - 39.5436088
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004158 — Jensen, Frederick C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Eastlake-eclectic multi-gabled frame house, spindled porches on north (flat roof, Tuscan columns) and west (mansard fishscale balustraded roof) facades, projecting half-octagonal bay with concave mansard between porches, patterned gable shingling, carved bargeboards. Photo p.1 white 2-gable front, bay, porches viewed.

## Match decision

Score 38.5, 1.5 m, 223 m2, margin 21.7; accepted.
Anchor = footprint ring vertex-mean (-111.45681242, 39.54353663),
never the NRHP point [-111.456825375, 39.54362178400004]. Footprint 222.8 m2,
dist 1.5 m, score 38.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 6.6 m, total 10.2 m scaled from Section 7/photos
vs footprint; Overture height 7.299117565155029 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Half-octagonal bay enlarged/raised with concave-mansard cone + balustrade rail, west porch given sloped mansard roof and spindle rails N/W, patterned-gable brackets/bargeboard bands added; planar openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 82004158 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Mansard fishscale west porch, half-octagonal concave-mansard bay and patterned gables are flattened into generic porches; openings sparse/bowtie
footprintProblem: none
Fix instructions: Model bay+mansard roofs explicitly, spindled porches N/W, patterned gable shingling/bargeboards, planar windows

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Mansard fishscale west porch, concave-mansard bay and patterned gables flattened
footprintProblem: none
Regression check: Porches/bay added vs stage 3 without irregular openings; no regression
Justification: Twin-gable white frame house, north/west porches and projecting bay readable vs photo, palette/footprint sound. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
