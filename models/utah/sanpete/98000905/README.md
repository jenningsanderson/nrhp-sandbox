---
nrhp_ref: '98000905'
name: Metcalf, James and Caroline M., House
state: utah
county: sanpete
city: Gunnison
address: 290 E 500 S
gers_id: c94f9bd5-ec1a-4c1d-be50-966847bff6d1
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.80972775
lat: 39.14524998
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000905.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000905.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000905
anchor:
  lon: -111.80972775
  lat: 39.14524998
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f450db86d1f35bc01294ec2296924340ee34e37ed1f35bc094803dcb989243405941c2e6d2f35bc08e7b4ed598924340ac3f1dead2f35bc0be8f59ac9792434005cd9d4fd3f35bc0128eb4af97924340ed8acf53d3f35bc0cbcd812f96924340f450db86d1f35bc01294ec2296924340
  bbox:
  - -111.8097734
  - 39.1452068
  - -111.8096616
  - 39.1452891
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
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

# 98000905 — Metcalf, James and Caroline M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1883 Metcalf House, small 1-story oolitic limestone, north symmetrical facade center door flanked by window pair, pedimented wood casings, gable roof brick chimneys both ends, rear stone lean-to shed extension broken-saltbox, boxed cornice, later rear frame addition. Photo p.1 viewed.

## Match decision

Score 35.7, 4.3 m, 77 m2, margin 35.7; accepted.
Anchor = footprint ring vertex-mean (-111.80972775, 39.14524998),
never the NRHP point [-111.80962427299994, 39.14522447500008]. Footprint 77.0 m2,
dist 4.3 m, score 35.7, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 6.0 m scaled from Section 7/photos
vs footprint; Overture height None m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Rear stone lean-to separated as broken-saltbox shed sloping down away from main gable (slope direction corrected), later frame addition in trim palette, north center door + window pair retained with pedimented casing band, end chimneys shrunk, stone palette darkened/warmed; planar openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

Stage 5 completion: rebuilt and rendered (north, east, west and south views); rear stone lean-to now in the darkened stone palette, distinct from the pale later frame addition, broken-saltbox shed sloping down away from the main gable. North center door/window pair, pedimented casing course and shrunk end chimneys retained; regular planar openings, no bowtie quads. `rounds/stage-5.gltf` byte-identical to candidate from clean no-args `sculpt.py`; FOOTPRINTS unchanged.

## Judge reviews

# JUDGE — 98000905 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Rear stone lean-to/broken-saltbox and later frame addition confused into front roof; chimneys oversized, stone too pale/uniform
footprintProblem: none
Fix instructions: Separate lean-to rear shed from main gable, center door+window pair north, pedimented casings, shrink end chimneys, stone palette

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Rear stone lean-to/broken-saltbox and frame addition confused; stone too uniform tan, chimneys oversized
footprintProblem: none
Regression check: Front symmetry/openings regularized vs stage 3; rear roof complexity without clear evidence
Justification: Small limestone gable house, center door/window pair and end chimneys match photo, rear/materials below bar. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
