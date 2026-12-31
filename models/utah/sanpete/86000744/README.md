---
nrhp_ref: '86000744'
name: Manti National Guard Armory
state: utah
county: sanpete
city: Manti
address: 50 E. One Hundred N
gers_id: d4344d0a-1eff-41bc-bff5-36464bb79c7e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.63592124
lat: 39.26625969
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000744.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000744.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000744
anchor:
  lon: -111.63592124
  lat: 39.26625969
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000b796c970bce85bc0785cf9d115a24340c901bb9abce85bc0eae687b608a24340b3f0f5b5aee85bc0559d7a4908a2434012f92ea5aee85bc035e8f0b50ca2434017821c94b0e85bc0056454be0ca243402fc4ea8fb0e85bc0588a89720ea24340ef3cf19cade85bc0e7165f590ea24340f558e9a4ade85bc0ee3b2b0e0ca24340f1d8cf62a9e85bc0ad4c9dec0ba243406823d74da9e85bc097dd38ce12a243407aa86dc3a8e85bc0c761d5c512a2434092ea3bbfa8e85bc090b86c1915a24340a19fa9d7ade85bc0d1a7fa3a15a24340ef810cd3ade85bc066f107a815a243403d8a2947b7e85bc0b94b87f315a243404fb0ff3ab7e85bc0645529e219a24340799109f8b5e85bc094d9c5d919a24340f0db10e3b5e85bc0f011d66b1fa243403d450e11b7e85bc0c08d39741fa24340850b7904b7e85bc0592cea3823a2434000917efbbae85bc09b1b785a23a2434041800c1dbbe85bc0c35d62d119a243405305a392bae85bc0f3e1fec819a243400c3f389fbae85bc0a7e095c915a24340b796c970bce85bc0785cf9d115a24340
  bbox:
  - -111.6365115
  - 39.2658779
  - -111.6352995
  - 39.2667039
publishable: false
footprint_problem: merged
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

# 86000744 — Manti National Guard Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1936-38 Manti National Guard Armory, PWA Moderne: 2-story flat-roof long rectangular main block + flanking wings, front 3 sections by pilasters, center 3 recessed doors + raised parapet, wings taller stepped parapets, vertical end window panels, plastered stone; 1940s rear factory addition separately owned. Photo p.1 front viewed.

## Match decision

Score 90 point-in but 5092 m2 merged block trace rejected as building extent; model armory in north portion only, not filled; identity held.
Anchor = footprint ring vertex-mean (-111.63592124, 39.26625969),
never the NRHP point [-111.63620937699994, 39.266507475000026]. Footprint 5092.1 m2,
dist 0.0 m, score 90.0, sources ['Esri Community Maps'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 9.4 m scaled from Section 7/photos
vs footprint; Overture height None m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Identity still held (5092 m2 merged block trace; cache cannot prove north-portion extent). Model cut to armory front portion only (~40 m, factory addition excluded/not filled), 3 recessed doors with frames, pilasters, stepped wing parapets, vertical end panels; planar openings, subdivided flat roofs.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 86000744 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 2/2/2/4/2 = 2.40
Verdict: HELD
Largest discrepancy: Identity held; 71.0m model from 5092m2 merged block trace, far beyond armory front in photo; doors/pilasters/parapets weak
footprintProblem: merged
Fix instructions: Prove north-portion extent and cut model to it; 3 recessed doors, pilasters, stepped wing parapets, exclude factory addition

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held in tranche, stays HELD unless cache proves identity — it does not.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity/portion unproven in 5092m2 merged block trace; model still 41.8m, rear windows invented-looking
footprintProblem: merged
Regression check: Shrunk from 71.0m stage 3, front doors/panels added; rear opening complexity without evidence
Justification: Armory front tripartition readable vs photo, merged trace/detail hold it. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
