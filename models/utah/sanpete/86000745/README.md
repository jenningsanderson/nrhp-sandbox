---
nrhp_ref: '86000745'
name: Fairview City Hall
state: utah
county: sanpete
city: Fairview
address: 85 S. State
gers_id: 00f3df84-744f-4a21-9e72-793a821f04d1
overture_version: 1
status: finished
held_reason: null
identity_held: false
lon: -111.43893433
lat: 39.62673308
eave_height_m: 6.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000745.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000745.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000745
anchor:
  lon: -111.43893433
  lat: 39.62673308
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000661f1acc15dc5bc03bf1e6ba3ad04340767e9b0f19dc5bc04d2ec6c03ad04340178d6b3219dc5bc00e654dd136d0434090ccd9f115dc5bc008605edb36d04340661f1acc15dc5bc03bf1e6ba3ad04340
  bbox:
  - -111.4390379
  - 39.6266729
  - -111.4388304
  - 39.626793
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000745 — Fairview City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1936 Fairview City Hall, PWA Moderne: 1-story oolite limestone square plan, raised basement, flat roof, symmetrical 3-bay facade, narrow center door bay, flanking Palladian tripartite windows with elliptical fanlights main+basement, arched entrance, dentil band under cement coping. Photo p.1 viewed.

## Match decision

Score 90 point-in 224 m2 margin 52.8; accepted (450 m2 north trace rejected).
Anchor = footprint ring vertex-mean (-111.43893433, 39.62673308),
never the NRHP point [-111.43896107199998, 39.62676710300008]. Footprint 224.5 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 6.2 m, total 7.0 m scaled from Section 7/photos
vs footprint; Overture height None m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Palladian tripartite windows built as planar arch center + flanking narrow rectangular lights (main and basement), arched entrance enlarged, narrow center bay pilasters, dentil brackets + coping band, entrance steps widened; no bowtie slits.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 86000745 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Palladian tripartite windows with elliptical fanlights render as bowtie slits; raised basement/entrance steps and dentil coping weak
footprintProblem: none
Fix instructions: Build arched Palladian openings main+basement, arched entrance+steps, narrow center bay, dentil band/coping

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Dentil band/coping and basement Palladian windows simplified
footprintProblem: none
Regression check: Arched Palladian windows/fanlights/steps regularized vs stage-3 bowtie slits (painter artifact); no regression
Justification: Square oolite limestone city hall, symmetrical 3-bay facade and arched entrance match photo. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
