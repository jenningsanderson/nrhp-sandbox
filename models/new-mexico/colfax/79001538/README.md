---
nrhp_ref: '79001538'
name: Cowan, R. H., Livery Stable
state: new-mexico
county: colfax
city: Springer
address: 220 Maxwell Ave.
gers_id: c3346160-14a3-4439-ae5f-145d2524457f
overture_version: 3
status: finished
held_reason: null
lon: -104.5954095
lat: 36.35967122
eave_height_m: 5.0
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001538.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001538.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001538
sculpt: sculpt.py
anchor:
  lon: -104.5954095
  lat: 36.35967122
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006717c2201f265ac02fcf94e70b2e42404fd5f3241f265ac0ea76f695072e4240bf05234017265ac08b40ab82072e4240d647f13b17265ac03bd972d30b2e42406717c2201f265ac02fcf94e70b2e4240
  bbox:
  - -104.5956509
  - 36.3596042
  - -104.5951681
  - 36.3597383
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001538 — Cowan, R. H., Livery Stable

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos PDF viewed (west facade/south side, interiors). 1883 livery stable 50x140 ft, random ashlar sandstone, pitched green composition roof, west facade gable with rose window centred over entrance and inscription/date, big sliding glass/wood door flanked by 2/2 windows, shaped wood lintels, 12-inch roofline drop near midpoint, small high stall windows on north wall, hay-loft door under eaves at east end.

Nomination availability: Text PDF and Photos PDF both digitized and read/viewed.

## Match decision

Score 55.1, name-sim 0.83 'R.H. Cowan Livery Stable', 648.3 m2, 43.2x14.6 m outline matching nomination 42.7x15.2 m. Accepted.
Chosen primary GERS `c3346160-14a3-4439-ae5f-145d2524457f` v3, area 648.3 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-104.59540950, 36.35967122), never the NRHP point (-104.59527988199994, 36.35954940800008).

Identity concerns: strong (name similarity, dimension agreement).

Footprint problem: none major; rectangular outline agrees with nomination dimensions.

## Model / stages / palette / heights

Frame: u east at -0.4deg (west gable facade u=-21.6, east hay-loft end u=21.6), v north across 14.6 m.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 5.0 m / total 7.6 m. Eave 5.0 m/total 7.6 m from 50 ft width, roof pitch and photo; Overture height 3.71 m rejected as ML underestimate.
Gaps/inference: inscription/date lettering not modelled; roofline drop indicated by band only.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: random-ashlar sandstone colour/texture replacing beige; west sliding door enlarged with track, rose window enlarged, inscription panel with letter ticks; roofline drop modelled as two gable segments; denser high stall windows; green pitched roof kept. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — colfax 79001538 Cowan, R. H., Livery Stable

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/79001538-sheet.jpg, 79001538-render.png) and compared with nomination Section 7 text (cache-nm6/79001538-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/79001538-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 4/3/3/2.5/4.5 = 3.40
Verdict: HELD
Largest discrepancy: Random ashlar sandstone rendered flat beige; west facade big sliding door/rose window/inscription distorted or token.
footprintProblem: none

## Evidence critique
Long 50x140ft mass, green pitched roof, dimension-matching footprint and name identity are good - closest Colfax non-pass. Stall/hay-loft windows sparse; roofline drop only a band.
- Massing/roof 4: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 3: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 3: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 2.5: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 4.5: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Long 50x140ft mass, green pitched roof with modelled roofline drop, ashlar-toned walls, enlarged west sliding door/track, rose window and inscription panel; side stall windows still sparse. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 4/3/3.5/3.5/4.5 = 3.70
Verdict: PASS
Largest discrepancy: Sparse stall/hay-loft side windows.
footprintProblem: none
