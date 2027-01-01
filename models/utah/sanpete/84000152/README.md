---
nrhp_ref: '84000152'
name: Mount Pleasant Carnegie Library
state: utah
county: sanpete
city: Mount Pleasant
address: 24 E. Main St.
gers_id: 0fd0f686-d832-48ad-ad88-674e03703c26
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.45467503
lat: 39.54650888
eave_height_m: 5.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000152.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000152.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000152
anchor:
  lon: -111.45467503
  lat: 39.54650888
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007cae00f019dd5bc014742090f0c54340e2adf36f17dd5bc026b1ff95f0c54340530a157717dd5bc0b10b5064f7c543401c8fbeee19dd5bc09fce705ef7c5434028b0a5ec19dd5bc04d4c1762f5c543406ae44e441add5bc0b88c4061f5c54340e1455f411add5bc07e665aacf2c54340708d19f219dd5bc0132631adf2c543407cae00f019dd5bc014742090f0c54340
  bbox:
  - -111.4547282
  - 39.5464039
  - -111.4545555
  - 39.5466123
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

# 84000152 — Mount Pleasant Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1917 Mount Pleasant Carnegie Library, Prairie Style: 1-story brick, raised basement, low-pitch hip roof wide overhang, window banding, concrete band 3/4 up walls, central projecting bay dividing facade in thirds each 3 long windows + small square above, side entrances to bay under flat hoods on brick piers. Photo p.1 viewed.

## Match decision

Score 90 point-in 314 m2 margin 86.3; accepted.
Anchor = footprint ring vertex-mean (-111.45467503, 39.54650888),
never the NRHP point [-111.45463294799998, 39.54651375100008]. Footprint 314.4 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 5.4 m, total 7.4 m scaled from Section 7/photos
vs footprint; Overture height 5.125306606292725 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Prairie central projecting bay projected further and raised, facade-in-thirds window banding retained with small square windows added over central bay, concrete band emphasized, side entrance flat hoods enlarged on brick piers, wide hip eaves retained; planar openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 84000152 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Prairie central projecting bay dividing facade in thirds, window banding and concrete band are weak/bowtie under generic hip
footprintProblem: none
Fix instructions: Project central bay, 3 long windows+small square per third, side entrances with flat hoods, wide eaves

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Central projecting bay window banding reads as white lattice geometry; Prairie thirds/concrete band weak
footprintProblem: none
Regression check: Bay/banding added vs stage 3 but lattice trim is unevidenced complexity; openings otherwise regular
Justification: Low hip, wide overhang, brick/concrete palette fit photo, bay execution holds it. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
