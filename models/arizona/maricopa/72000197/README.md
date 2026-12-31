---
nrhp_ref: '72000197'
name: Farmer-Goodwin House
state: arizona
county: maricopa
city: Tempe
address: 820 Farmer Ave.
gers_id: 68917eef-defa-4328-aa08-e03156eb2c70
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.9528995
lat: 33.4213265
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000197.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000197.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000197
sculpt: sculpt.py
anchor:
  lon: -111.9528995
  lat: 33.4213265
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c05e61c1fdfc5bc0446e861bf0b54040c05e61c1fdfc5bc0e7012cf2ebb540403811fddafafc5bc0e7012cf2ebb540403811fddafafc5bc0446e861bf0b54040c05e61c1fdfc5bc0446e861bf0b54040
  bbox:
  - -111.952988
  - 33.421263
  - -111.952811
  - 33.42139
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000197 — Farmer-Goodwin House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features), `stage-5.gltf` (fix round, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence
Two-story unfired adobe lime plaster, simulated plaster quoins, low hipped corrugated-iron roof, low gable dormers 3 front/back 2 sides, blue eave/window/door trim, front/rear porches missing (Section 7). Front east to Farmer Ave inferred. NPS Text+Photos fetched cache-first sequentially to cache-az8-4
(Photos placeholder for recent listings, photos embedded in Text; old-listing
Photos PDFs rendered and viewed where noted). Mapillary not used: NPS
text/photos sufficient, or substitute GetAsset text cited above.

## Match decision
Chosen GERS `68917eef-defa-4328-aa08-e03156eb2c70` v1, score 35.5, dist 4.5 m,
area 231 m2, name None. score35.5 dist4.5 margin6.8 over neighbour.
Anchor = footprint ring vertex-mean (-111.95289950, 33.42132650), never NRHP point [-111.95292244899997, 33.42143058100004].
Held/identity: identity_held thin margin; nearest assumptive.

## Model / stages / palette / heights
1. Footprint-rooted massing/roof per nomination (frame u at 0 deg).
2. Flat dark strip-panel openings (trim backing, sub-panels <=1.1 m) only on
   modelled wall planes, regular documented rhythm; no openings on every wall.
3. Documented palette/TEXTURE stucco, bands/porch/dormers/chimneys attached and
   seated; flat roofs pale inset behind parapets; accent dark glass only.
Heights eave 6.4 m / total 8.6 m. Gaps/inference flagged above;
unseen elevations follow documented rhythm only where stated.
5. Fix round (stage-5 = candidate): dormers completed 3 front (E) + 3 back (W) + 2 per side (S/N), seated breaking eave; blue trim carried by trim material recoloured blue [0.20,0.32,0.55] in sculpt.py main(), accent reset to dark glass only (was blue glass); simulated quoins added, undocumented chimney removed, north lower openings added. Thin-margin identity cap remains; no GERS/footprint/anchor change.

## Judge reviews

# Judge — 72000197 (Maricopa, tranche az8-4)

Scores: 3.5/3.5/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: thin-margin identity (score 35.5, margin 6.8) caps footprint fit; dormers are modelled east+south only vs documented three front/back and two per side, and blue trim is rendered as blue glass panels
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt. Evidence: cache-az8-4 nomination Section 7 text and photos (Photos PDF for old listings, photos embedded in Text for recent listings; GetAsset substitute labelled where used), README evidence/match/palette, sculpt.py build/openings, and front+opposite renders of candidate.gltf. Renderer ignores wall TEXTURE (walls read pale in render) and painter-sorts panelized walls, so materials are judged from sculpt.py palette/TEXTURE and bowtie shards are distinguished from opening geometry in code.

Critique: Two-story adobe block with low hipped corrugated-iron roof, lime-plaster stucco TEXTURE/cream palette, regular casement strip panels and correctly absent front/rear porches matches Section 7 and the east-facade photo; model 16.6x14.2m vs footprint 16.4x14.0m. East dormers (3) plus south dormers (2) are seated breaking the eave, but back/north dormers missing, simulated plaster quoins absent, eave/window/door blue trim is conflated into accent [0.20,0.28,0.42] opening panels, and the chimney is not documented in the quoted Section 7 text. North elevation upper openings only.

Regression/detail check: Regression/detail: dormer/opening rhythm regular where present, no detached dormers; completeness of dormer count is the detail failure. Thin-margin cap applied. candidate==stage-3 hash verified.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: thin-margin identity (score 35.5, margin 6.8) caps footprint fit at 3; model 16.6x14.2m is larger than documented approx 40x30ft plan and simulated quoins are same-colour/invisible
footprintProblem: none

Critique: Stage-5 front/opposite renders verify dormers completed 3 front (E) + 3 back (W) + 2 per side (S/N), seated breaking the low hipped eave, regular casements on all elevations including north lower, correctly absent porches, undocumented chimney removed. Blue trim now carried by trim material [0.20,0.32,0.55] in sculpt.py main() (eave band and opening backing in render), accent reset to dark glass only -- no longer blue glass. Lime-plaster stucco TEXTURE/cream palette and corrugated-iron grey roof judged from README/sculpt.py (renderer ignores TEXTURE).
Regression/detail check: vs stage-3 dormer count and trim/glass separation fixed, opening/dormer rhythm regular, no complexity without evidence; candidate==stage-5 hash verified. Identity cap honest, mean below pass bar.
