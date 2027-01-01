---
nrhp_ref: '89002000'
name: US Post Office--Springville Main
state: utah
county: sanpete
city: Springville
address: 309 S. Main
gers_id: 7c0020f5-024b-43ec-96a4-20c813f6556c
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.6102578
lat: 40.1622437
eave_height_m: 5.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002000.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002000.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002000
anchor:
  lon: -111.6102578
  lat: 40.1622437
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000578451ff0fe75bc005268117c71444404b636a0110e75bc0b55373b9c1144440290c25ee0ce75bc0615518b6c1144440352d0cec0ce75bc0b2272614c7144440578451ff0fe75bc005268117c7144440
  bbox:
  - -111.6103519
  - 40.1621616
  - -111.6101637
  - 40.1623258
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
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

# 89002000 — US Post Office--Springville Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Springville Main Post Office, Colonial Revival 1-story red brick on raised basement, flat symmetrical west facade 5 segmental-arch bays, centered entry double doors/sidelights/transom/eagle, granite stairs, limestone sills/panels, brick dentil cornice, slate hip roof front half + tar rear, louvered vents like chimneys at ridge ends. Photo p.1 viewed. NOTE Springville is Utah County; record in Sanpete tranche as supplied.

## Match decision

Nearest 21.5 m score 18.5, 289 m2 16x18 m convergence with 5-bay post office; assumptive identity held.
Anchor = footprint ring vertex-mean (-111.6102578, 40.1622437),
never the NRHP point [-111.61054677199996, 40.162174040000025]. Footprint 289.1 m2,
dist 21.5 m, score 18.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 5.8 m, total 8.8 m scaled from Section 7/photos
vs footprint; Overture height 5.134389400482178 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Identity still held (21.5 m/score 18.5, Springville record in Sanpete tranche; cache cannot prove identity/location). Hip lowered and confined to front (west) half with flat rear roof, 5 regular segmental-arch bays as planar quads, centered entry with sidelights + eagle panel, granite steps widened, ridge vents retained; basement windows unburied.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

Stage 5 completion: rebuilt and rendered (west facade view); eagle roundel made outward-facing over the centered entry, total height reconciled to 8.2 m (ridge-vent top). Five regular segmental-arch bays with sidelights, granite steps, dentil cornice, lowered front-half slate hip with flat rear roof; identity remains held as noted. No bowtie quads. `rounds/stage-5.gltf` byte-identical to candidate from clean no-args `sculpt.py`; FOOTPRINTS unchanged.

## Judge reviews

# JUDGE — 89002000 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity held (21.5m, score 18.5; Springville record in Sanpete tranche); oversized slate hip, 5 segmental-arch bays bowtie, eagle/steps weak
footprintProblem: unsure-match
Fix instructions: Prove identity/location first; lower hip to front-half slate, 5 regular arched bays, centered entry/sidelights, granite steps, ridge vents

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held in tranche, stays HELD unless cache proves identity — it does not.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/4/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven (21.5m, score 18.5; Springville record in Sanpete tranche); ridge vent cube detached-looking/oversized
footprintProblem: unsure-match
Regression check: 5 segmental-arch bays/steps and slate-hip/front-flat-rear roof improved vs stage 3; vent geometry regression
Justification: Colonial Revival brick post office facade matches Section 7, identity held. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
