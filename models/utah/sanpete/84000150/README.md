---
nrhp_ref: '84000150'
name: Manti Carnegie Library
state: utah
county: sanpete
city: Manti
address: 12 S. Main St.
gers_id: fd92876a-caad-4b08-9ee4-2805cb55854f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.63379512
lat: 39.26510814
eave_height_m: 6.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000150.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000150.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000150
anchor:
  lon: -111.63379512
  lat: 39.26510814
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000002da3474291e85bc0f01307d0efa14340c705b17d92e85bc07fceeedaefa14340c100c28792e85bc0fee19d32eda14340bcd3f8e090e85bc01c295b24eda14340333509de90e85bc06e3b2300eea14340e6df788890e85bc01b3dc8fceda1434086c0368790e85bc01b99ec44eea14340cf75d0db8ee85bc0a420d335eea14340c354e9dd8ee85bc027eb81a0eda14340b8955e9b8de85bc098309a95eda14340411d458c8de85bc01917b3caf1a143405859db148fe85bc066101fd8f1a1434075b7a1188fe85bc0a35c1abff0a143400f45813e91e85bc0029365d2f0a143402da3474291e85bc0f01307d0efa14340
  bbox:
  - -111.6339435
  - 39.2650495
  - -111.6336394
  - 39.265193
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000150 — Manti Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1910-11 Manti Carnegie Library: 1-story tan brick square, raised ashlar basement, flat roof, Classical Revival, symmetrical facade, projecting pedimented portico on brick piers, pilasters, dentil/modillion cornice + parapet, monumental arched entrance with keystone, pediment-shaped stucco moldings. Photo p.1 viewed.

## Match decision

Score 38.3, 1.7 m, 276 m2, margin 26.2; accepted (trace incl portico/steps).
Anchor = footprint ring vertex-mean (-111.63379512, 39.26510814),
never the NRHP point [-111.63387891699995, 39.265168534000054]. Footprint 276.3 m2,
dist 1.7 m, score 38.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 6.6 m, total 8.6 m scaled from Section 7/photos
vs footprint; Overture height 4.318184852600098 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Plan trimmed from 26.7 m trace to square library extent, monumental full-height pedimented portico on brick piers (replacing slab canopy), arched entrance with keystone retained/enlarged, pilasters + dentil parapet band, wide steps; planar openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 84000150 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Monumental pedimented portico on brick piers with arched entrance/keystone reduced to small canopy; plan stretched 26.7m
footprintProblem: too-big
Fix instructions: Build full-height pedimented portico+steps, pilasters/dentil parapet, arched entrance; trim to library extent

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Monumental arched entrance/keystone small within portico; plan still stretched 21.9x12.0m for square library
footprintProblem: too-big
Regression check: Pedimented portico on piers/steps added and plan shrunk vs stage 3; openings regular, no regression
Justification: Tan-brick Classical Revival library identifiable vs photo, scale/arch below bar. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
