---
nrhp_ref: '88001546'
name: Air Science
state: new-mexico
county: dona_ana
city: Las Cruces
address: NE corner of N. Horseshoe and Espina St., NMSU
gers_id: a3c9657c-cd27-4f2e-8f96-14e722923ceb
overture_version: 2
status: finished
held_reason: null
lon: -106.75580534
lat: 32.28325906
eave_height_m: 8.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001546.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001546.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001546
sculpt: sculpt.py
anchor:
  lon: -106.75580534
  lat: 32.28325906
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000005a8041f5eb05ac0e871ce3e45244040f261516c60b05ac05aa3795b44244040e7b6330260b05ac06decc84741244040466348a95fb05ac04b36c3b23e24404059a9fb5b5db05ac0454541953f24404005a8041f5eb05ac0e871ce3e45244040
  bbox:
  - -106.7558852
  - 32.2831634
  - -106.7556982
  - 32.2833632
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001546 — Air Science

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 read (Photos PDF not digitized; text-only evidence). 1907 Trost and Trost three-story California Mission Revival masonry/stucco building (brick plastered over), French tile hip roof with overhang and rafter extensions, arched entry with relief crest/keystone, single door with sidelites and arched transom, arched second-floor windows, large oval vents below overhang, rectangular plan; now William Conroy Honors Center.

Nomination availability: Text PDF digitized and read; Photos PDF not yet digitized (placeholder) — text-only evidence.

## Match decision

Score 36.7, dist 3.3 m, 260.7 m2, Overture name 'William Conroy Honors Center' (renamed, same building). NMSU Center for the Arts north rejected. Accepted.
Chosen primary GERS `a3c9657c-cd27-4f2e-8f96-14e722923ceb` v2, area 260.7 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-106.75580534, 32.28325906), never the NRHP point (-106.75585391299995, 32.28337589500006).

Identity concerns: strong by renamed Overture name and distance; facade direction inferred from Horseshoe position.

Footprint problem: none major; rectangular outline.

## Model / stages / palette / heights

Frame: u SSE at -77.1deg along long block u[-10.0,9.6], v ENE; Horseshoe/east facade at v=8.1 (facade reading flagged, photos not digitized).

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 8.5 m / total 10.5 m. Eave 8.5 m/total 10.5 m from three-story form; Overture height 6.02 m flagged as low. Inference.
Gaps/inference: crest/keystone and rafter extensions simplified; oval vents as discs.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: three-story fenestration completed on all elevations (ground rectangular, arched second/third levels, regular bays); oval vents, entry crest and rafter extensions; French tile hip roof in terracotta, stucco walls; facade direction still text-only inference as flagged. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — dona_ana 88001546 Air Science

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/88001546-sheet.jpg, 88001546-render.png) and compared with nomination Section 7 text (cache-nm6/88001546-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/88001546-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: Three-story fenestration sparse (arched second-floor windows present but ground/third levels thin) and facade direction inferred, text-only evidence (photos not digitized).
footprintProblem: none

## Evidence critique
French tile hip roof with overhang, arched entry and oval vent read; identity strong by renamed 'William Conroy Honors Center'. Crest/keystone/rafter extensions simplified. Just below pass.
- Massing/roof 3.5: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 3: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 3: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 3.5: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 4: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Three-story fenestration completed all elevations (arched upper levels), oval vents, entry crest, rafter extensions, terracotta French tile hip roof, stucco; facade direction remains text-only inference. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 4/4/3.5/4/4 = 3.90
Verdict: PASS
Largest discrepancy: Facade direction inferred (text-only evidence, no photos).
footprintProblem: none
