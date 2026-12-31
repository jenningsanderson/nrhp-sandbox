---
nrhp_ref: '80003956'
name: Crawforth, Charles, Farmstead
state: utah
county: sanpete
city: Spring City
address: SW of Spring City on Pigeon Hollow Rd.
gers_id: c165541e-525e-4872-8da2-f0c40fb8b185
overture_version: 5
status: finished
held_reason: null
identity_held: false
lon: -111.51258048
lat: 39.45450027
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003956.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003956.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003956
anchor:
  lon: -111.51258048
  lat: 39.45450027
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000e15e3fccde05bc013d154f42cba43401406651acde05bc013d154f42cba43404aa6f919cde05bc089cd6cfc2eba4340ccf10a44cfe05bc01e8d43fd2eba4340ccf10a44cfe05bc0c0aa1f402bba43400e15e3fccde05bc0556af6402bba43400e15e3fccde05bc013d154f42cba4340
  bbox:
  - -111.5126505
  - 39.4544449
  - -111.5125184
  - 39.454559
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003956 — Crawforth, Charles, Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1884 oolite limestone 2-story I-house, hall-parlor, unusual 4-over-3 facade fenestration, pedimented window heads, door transom, small brick gable-end stove chimneys, rear stone T wing; farmstead outbuildings not modelled. Photos p.1 distant view viewed.

## Match decision

Score 90 point-in-footprint 116 m2 margin 71.4; accepted, house only of farmstead.
Anchor = footprint ring vertex-mean (-111.51258048, 39.45450027),
never the NRHP point [-111.51261641399998, 39.45445390100008]. Footprint 116.4 m2,
dist 0.0 m, score 90.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 6.2 m, total 8.6 m scaled from Section 7/photos
vs footprint; Overture height 6.535377502441406 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Judge reviews

# JUDGE — 80003956 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: 4-over-3 facade fenestration not legible; several windows render as bowtie/X quads instead of regular rectangles
footprintProblem: none
Fix instructions: Rebuild openings as planar regular rectangles in documented 4-over-3 rhythm; sharpen pedimented heads/transom and rear T-wing junction

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.
