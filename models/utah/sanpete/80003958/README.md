---
nrhp_ref: '80003958'
name: Lewellyn, John T., House
state: utah
county: sanpete
city: Wales
address: Main St.
gers_id: 5d358478-8e2f-42a4-9737-b5907f2c2292
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.635423
lat: 39.4857345
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003958.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003958.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003958
anchor:
  lon: -111.635423
  lat: 39.4857345
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000037c478cdabe85bc095f1ef332ebe434037c478cdabe85bc06118b0e42abe4340f14bfdbca9e85bc06118b0e42abe4340f14bfdbca9e85bc095f1ef332ebe434037c478cdabe85bc095f1ef332ebe4340
  bbox:
  - -111.635486
  - 39.485684
  - -111.63536
  - 39.485785
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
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

# 80003958 — Lewellyn, John T., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1.5-story red brick hall-parlor, faces east, main block 34x17 ft, 3-bay window-door-window facade repeated above in gabled wall dormers, rear brick T extension dormered, porches flanking T, pedimented heads, cornice returns, gable finials. Photo p.1 east facade viewed.

## Match decision

Score 90 point-in 121 m2 margin 72.6; accepted.
Anchor = footprint ring vertex-mean (-111.635423, 39.4857345),
never the NRHP point [-111.63540950499998, 39.48574489600003]. Footprint 120.9 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.4 m scaled from Section 7/photos
vs footprint; Overture height 4.8940510749816895 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Aligned east 3-bay window-door-window with dormers at same .2/.5/.8 bays (dormers widened), planar quad openings, flanking rear-T porches enlarged (depth 2.1, wider span, 4 cols), cornice-return band + gable finials added; foundation plinth shrunk from full trace to main block.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 80003958 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: East 3-bay window-door-window rhythm and its repetition in gabled wall dormers are weak/bowtie; flanking porches undersized
footprintProblem: none
Fix instructions: Align facade+dormer bays exactly, planar windows, enlarge porches flanking rear T, add cornice returns/finials

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Pedimented heads/cornice returns/finials simplified; rear T dormers weak
footprintProblem: none
Regression check: No regression vs stage 3; bowtie openings were painter artifact, stage-5 openings regular with mullions, ground slab removed
Justification: East 3-bay window-door-window repeated in gabled wall dormers now readable both azimuths, flanking porches present, red brick palette correct vs photo/Section 7. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
