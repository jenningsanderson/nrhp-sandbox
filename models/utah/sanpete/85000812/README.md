---
nrhp_ref: '85000812'
name: Moroni High School Mechanical Arts Building
state: utah
county: sanpete
city: Moroni
address: 350 N. Center St.
gers_id: f3582df9-7470-4392-8b97-f2045292cf84
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.58351054
lat: 39.5306754
eave_height_m: 8.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000812.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000812.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000812
anchor:
  lon: -111.58351054
  lat: 39.5306754
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006dc7d45d59e55bc00feb32a1eec343404f690e5a59e55bc0ffe7d5a5ebc34340c712d6c658e55bc0ffe7d5a5ebc34340de54a4c258e55bc07780cc73e9c34340ec0b321356e55bc047fc2f7ce9c34340dae55b1f56e55bc0d841caf4f0c34340d938acba58e55bc008c666ecf0c34340261b0fb658e55bc00feb32a1eec343406dc7d45d59e55bc00feb32a1eec34340
  bbox:
  - -111.5835795
  - 39.5305619
  - -111.5833786
  - 39.5307909
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000812 — Moroni High School Mechanical Arts Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1935-36 Moroni High School Mechanical Arts Building: large 2-story limestone box, rectangular plan, low-pitch hipped roof, centrally placed 2-story entrance portico with gable roof, heavy cornice returns, round-arch upper window, molded cornice over door, corner quoins, symmetrical openings. Photo p.1 long facade + central portico viewed.

## Match decision

Nearest 11.0 m score 29.0 (<34) 382 m2, identical-design convergence; assumptive identity held.
Anchor = footprint ring vertex-mean (-111.58351054, 39.5306754),
never the NRHP point [-111.58345914499995, 39.530890224000075]. Footprint 381.8 m2,
dist 11.0 m, score 29.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 8.2 m, total 10.4 m scaled from Section 7/photos
vs footprint; Overture height 6.237574100494385 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Identity still held (11.0 m/score 29.0; cache cannot prove it). Central 2-story gabled entrance portico projected/enlarged full scale with cornice returns, round-arch upper window enlarged, corner quoins added, hip lowered; planar symmetrical openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 85000812 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity held (11.0m, score 29.0); central 2-story gabled entrance portico and round-arch upper window tiny under oversized hip
footprintProblem: unsure-match
Fix instructions: Prove identity; enlarge portico+cornice returns, round-arch window, quoins, symmetrical planar openings, lower hip

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held in tranche, stays HELD unless cache proves identity — it does not.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven (11.0m, score 29.0); quoins/cornice detail weak
footprintProblem: unsure-match
Regression check: Central gabled portico/round-arch window strengthened, plan shrunk vs stage 3; no regression
Justification: 2-story limestone mechanical-arts box with low hip and central portico matches photo, identity held. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
