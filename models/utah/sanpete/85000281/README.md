---
nrhp_ref: '85000281'
name: Fairview Tithing Office/Bishop's Storehouse
state: utah
county: sanpete
city: Fairview
address: 60 W. 100 South
gers_id: f0b31535-77bf-417f-822c-34f38777b9d5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.4406163
lat: 39.62670395
eave_height_m: 4.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000281.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000281.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000281
anchor:
  lon: -111.4406163
  lat: 39.62670395
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006af008b831dc5bc04258326c39d0434086b8286934dc5bc0069ca56439d04340685a626534dc5bc0e42d573f36d043404c9242b431dc5bc020eae34636d043406af008b831dc5bc04258326c39d04340
  bbox:
  - -111.4406989
  - 39.6266555
  - -111.4405337
  - 39.6267524
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000281 — Fairview Tithing Office/Bishop's Storehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1908 Fairview Tithing Office Type No.2: 1-story square red brick, coursed sandstone foundation, pyramid roof, asymmetrical south facade halved by buttress with sandstone block, arched porch inset SE corner (door between windows, small arched opening east), 3 sash windows other half, sandstone sills/lintels, triangular roof vents front/back, dormers E/W. Photo p.1 viewed.

## Match decision

Nearest 6.6 m score 33.4 (<34) 150 m2 square plan convergence; assumptive identity held.
Anchor = footprint ring vertex-mean (-111.4406163, 39.62670395),
never the NRHP point [-111.44047584799995, 39.626761369000064]. Footprint 149.5 m2,
dist 6.6 m, score 33.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.8 m scaled from Section 7/photos
vs footprint; Overture height 5.154210567474365 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Identity still held (6.6 m/score 33.4; cache cannot prove it). Arched SE inset porch built out with arch openings + corner column, buttress enlarged with sandstone block, 3 sash windows other half retained, triangular roof vents added, E/W dormers only, invented central chimney removed; planar openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 85000281 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/2/2/4/2 = 2.60
Verdict: HELD
Largest discrepancy: Identity held (6.6m, score 33.4); signature arched porch inset SE corner and buttress-halved south facade absent, dormers/chimney invented-looking
footprintProblem: unsure-match
Fix instructions: Prove identity; cut arched SE porch, buttress with sandstone block, 3 sash other half, triangular vents, E/W dormers only

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held in tranche, stays HELD unless cache proves identity — it does not.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity unproven (6.6m, score 33.4); buttress halving south facade absent, chimney/dormer oversized
footprintProblem: unsure-match
Regression check: Arched inset SE porch now present vs stage 3; no opening regression
Justification: Square red-brick pyramid-roof tithing office with arched porch matches Section 7 form, identity held. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
