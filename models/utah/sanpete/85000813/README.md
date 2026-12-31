---
nrhp_ref: '85000813'
name: Mount Pleasant High School Mechanical Arts Building
state: utah
county: sanpete
city: Mount Pleasant
address: 150 N. State St.
gers_id: e127b109-3009-477e-b158-1cea8d0d1171
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.45432317
lat: 39.54942557
eave_height_m: 8.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000813.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000813.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000813
anchor:
  lon: -111.45432317
  lat: 39.54942557
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000cb15399f15dd5bc0612de34b4dc64340ebc726f911dd5bc0f6ecb94c4dc643408087fdf911dd5bc07f07509d58c6434002bfa14b13dd5bc07f07509d58c64340385f364b13dd5bc0406ce9d154c643409675a49f15dd5bc0abac12d154c64340cb15399f15dd5bc0612de34b4dc64340
  bbox:
  - -111.4544448
  - 39.5492339
  - -111.454222
  - 39.5495793
publishable: true
footprint_problem: too-big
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

# 85000813 — Mount Pleasant High School Mechanical Arts Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1935-36 Mount Pleasant High School Mechanical Arts Building: large 2-story limestone box, rectangular plan, low-pitch hipped roof, centrally placed 2-story entrance portico with gable roof, heavy cornice returns, round-arch upper window, molded cornice over door, corner quoins, symmetrical openings. Photo p.1 long facade + central portico viewed.

## Match decision

Score 90 point-in 573 m2 margin 90; accepted.
Anchor = footprint ring vertex-mean (-111.45432317, 39.54942557),
never the NRHP point [-111.45441898999997, 39.54939795400003]. Footprint 573.4 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 8.2 m, total 10.4 m scaled from Section 7/photos
vs footprint; Overture height 4.666496276855469 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Shortened from 38.2 m trace to rectangular school extent (~27.5 m facade, not filled), roof closed/subdivided (notch/hole fix) and hip lowered, central gabled portico projected full scale, round-arch window enlarged, quoins/cornice; planar symmetrical openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 85000813 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: 38.2m-long volume with roof notch/hole; central gabled portico/round-arch window weak vs photo, openings bowtie rows
footprintProblem: too-big
Fix instructions: Shorten to rectangular school extent, close roof, project central portico, quoins/cornice, regular symmetrical windows

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Portico shallow, corner quoins/molded cornice simplified; depth still large in 573m2 trace
footprintProblem: too-big
Regression check: Shrunk from 38.2m stage-3 length, roof notch/hole removed, openings regular; no regression
Justification: Long limestone facade, symmetrical openings, central gabled portico and round-arch window match photo. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
