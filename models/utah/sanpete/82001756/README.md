---
nrhp_ref: '82001756'
name: Sorensen, Dykes, House
state: utah
county: sanpete
city: Ephriam
address: 2nd East St.
gers_id: 32fbbefe-2f74-4e7f-9643-4d571de90f07
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.58218798
lat: 39.3542504
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001756.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001756.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001756
anchor:
  lon: -111.58218798
  lat: 39.3542504
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000902fa18243e55bc07f49cf9959ad4340c6cf358243e55bc0ce4eab8d56ad434044e048a041e55bc0ce4eab8d56ad434044e048a041e55bc07f49cf9959ad4340902fa18243e55bc07f49cf9959ad4340
  bbox:
  - -111.5822455
  - 39.3542039
  - -111.5821305
  - 39.3542969
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001756 — Sorensen, Dykes, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1-story adobe pair-house Type IVA, two rooms wide, small square room flanked by larger room under symmetrical gable, recessed front porch ~5 ft deep where roof projects over smaller room, south wall extends to front line, two chimneys on smaller room, rear shed, tarpaper over adobe. Photo p.1 porch front viewed.

## Match decision

Score 39.1, 0.9 m, 102 m2, margin 30.1; accepted.
Anchor = footprint ring vertex-mean (-111.58218798, 39.3542504),
never the NRHP point [-111.58222008199999, 39.35419607500006]. Footprint 101.7 m2,
dist 0.9 m, score 39.1, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 3.4 m, total 5.8 m scaled from Section 7/photos
vs footprint; Overture height 3.513695001602173 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Lowered roof ridge 5.8->5.2 m to photo pitch (TOTAL updated), chimneys shrunk to .55 m, recessed ~5 ft front porch made readable: front-line columns + projecting shed roof over recess, door/window moved onto recessed back wall (not floating on front plane), south wall to front line retained; planar openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 82001756 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Roof pitch/mass too steep and recessed ~5ft front porch where roof projects over smaller room is not readable; chimneys oversized
footprintProblem: none
Fix instructions: Lower roof to photo pitch, cut in recessed porch with south wall to front line, shrink chimneys, regular openings

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Recessed ~5ft front porch under projecting roof still absent as open porch; long facade blank where photo shows porch
footprintProblem: none
Regression check: Pitch lowered and openings regularized vs stage 3, no new complexity; porch fix incomplete
Justification: Adobe pair-house massing/chimneys/rear shed plausible and footprint fits, but signature recessed porch not modeled. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
