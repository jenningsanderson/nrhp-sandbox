---
nrhp_ref: '97001629'
name: Anderson, Lewis and Clara, House
state: utah
county: sanpete
city: Manti
address: 542 S. Main
gers_id: 7bffa425-5aa5-49d0-9687-d5dc48a083e7
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.637453
lat: 39.25756092
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001629.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001629.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001629
anchor:
  lon: -111.637453
  lat: 39.25756092
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001585025bcae85bc075a5af31f9a04340ea5509bbcde85bc081af8d1df9a04340435953b4cde85bc094540152f6a043406f884c54cae85bc0f38a4c65f6a043401585025bcae85bc075a5af31f9a04340
  bbox:
  - -111.6375568
  - 39.2575171
  - -111.6373492
  - 39.2576048
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001629 — Anderson, Lewis and Clara, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1896 Lewis & Clara Anderson House, 2-story red brick Queen Anne central-block-with-projecting-bays, asymmetrical wings/porches, pedimented entrance portico on slender columns offset beside gablet wing, hip-roof side wing, diagonal corner wing gable + decorated parapet, turned-post porches front/back, sandstone water table/lintels/stringcourses, corbelled chimney, oriel window. Photo p.1 viewed.

## Match decision

Nearest 13.1 m score 26.9 (<34) 168 m2, Main St frontage/size convergence; assumptive identity held.
Anchor = footprint ring vertex-mean (-111.637453, 39.25756092),
never the NRHP point [-111.63740210199995, 39.25739985600006]. Footprint 167.6 m2,
dist 13.1 m, score 26.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 7.0 m, total 10.6 m scaled from Section 7/photos
vs footprint; Overture height 5.143558025360107 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Identity still held (13.1 m/score 26.9; cache cannot prove it). Central-block-with-projecting-bays built out: west projecting bay + oriel with conical cap, offset pedimented portico, hip side wing retained, diagonal corner wing parapet/brackets, sandstone stringcourses; planar openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

Stage 5 completion: rebuilt and rendered (west bay/porch view); projecting-bay windows made outward-facing, oriel glazing added, sandstone stringcourses moved clear of window heads/sills, chimney shrunk. Offset pedimented portico, diagonal corner wing and parapet retained; identity remains held as noted. Regular planar openings, no bowtie quads. `rounds/stage-5.gltf` byte-identical to candidate from clean no-args `sculpt.py`; FOOTPRINTS unchanged.

## Judge reviews

# JUDGE — 97001629 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 2/2/2/4/2 = 2.40
Verdict: HELD
Largest discrepancy: Identity held (13.1m, score 26.9); Queen Anne projecting bays, diagonal corner wing, porches, oriel and decorated parapet absent—plain hip-roof box
footprintProblem: unsure-match
Fix instructions: Prove identity; build central-block+bays, offset pedimented portico, hip side wing, diagonal gable, sandstone bands, oriel

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held in tranche, stays HELD unless cache proves identity — it does not.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity unproven (13.1m, score 26.9); diagonal corner wing, turned-post porches, oriel and decorated parapet weak/absent
footprintProblem: unsure-match
Regression check: Projecting bays/portico added vs stage-3 plain hip box, openings regular; no regression
Justification: Red-brick Queen Anne hip/gablet/porch form partially matches photo p.1, identity/detail hold it. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
