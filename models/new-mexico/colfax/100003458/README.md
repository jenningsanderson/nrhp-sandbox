---
nrhp_ref: '100003458'
name: Cimarron Mercantile
state: new-mexico
county: colfax
city: Cimarron
address: 709 S. Collison St.
gers_id: 12c70cfe-60e3-4616-9d75-b75480bfd3d7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.92076667
lat: 36.50414353
eave_height_m: 3.8
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003458.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003458.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003458
sculpt: sculpt.py
anchor:
  lon: -104.92076667
  lat: 36.50414353
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000ff8e4d97ea3a5ac06d10f7a2874042403bd8ac44ea3a5ac0d12b54ed89404240b0ce8cd9ed3a5ac03605323b8b404240b0b783c7ed3a5ac02a858abb8b4042401a4e999bef3a5ac02f70d4658c4042405b689da7f03a5ac05764cff984404240bb8d171cef3a5ac057ac866984404240504dee1cef3a5ac004ae2b6684404240e0dffb76ed3a5ac00afbd1cb83404240c813f70eed3a5ac014cb2dad864042406ec5596cee3a5ac0738baf2c8740424074852d2cee3a5ac067a9abf188404240ff8e4d97ea3a5ac06d10f7a287404240
  bbox:
  - -104.9209384
  - 36.5040221
  - -104.9205486
  - 36.5042846
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003458 — Cimarron Mercantile

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 read; floor plans and historic photos in Text PDF viewed (Photos endpoint placeholder). c.1895 two adobe buildings joined c.1925, one-story U-plan, adobe/structural tile/concrete, long side-gable corrugated-metal roof with cross-gable/dormer at south end, south temple-front with symmetrical centre door flanked by windows, north storefront, continuous post-and-beam portal with Spanish tile along west front wrapping the north storefront, c.1940 warehouse addition, small adobe apartment east.

Nomination availability: Text PDF digitized with embedded plans/historic photos viewed; Photos PDF is a placeholder (not separately digitized).

## Match decision

Top candidate accepted provisionally: score 32.5 (<34), dist 7.5 m, 514.0 m2, Overture name 'Barlow, Sanderson, and Company Stage Office' (nomination other name Wells Fargo & Co. Office); notched outline north of point fits U-plan with east warehouse wing. Schwenk's Hall/Old Jail alternatives rejected by position/form.
Chosen primary GERS `12c70cfe-60e3-4616-9d75-b75480bfd3d7` v2, area 514.0 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-104.92076667, 36.50414353), never the NRHP point (-104.92087699999996, 36.503971000000035).

Identity concerns: provisional/assumptive: score below 34 and Overture name differs from nomination name; identity rests on distance, U-plan outline and stage-office other name.

Footprint problem: main block + east warehouse/apartment merged in one notched outline; modelled as two masses. East apartment may be part of warehouse wing outline.

## Model / stages / palette / heights

Frame: u NNE at 77.1deg along main block (south temple front u=-12.6, north storefront u=13.1), v WNW; main block v[2.6,12.9], east warehouse wing u[3.4,11.4] v[-17.4,2.6], portal on west v=12.9.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 3.8 m / total 5.6 m. Eave 3.8 m/total 5.6 m from one-story form, plans and historic photos; Overture height 2.60 m rejected as ML underestimate.
Gaps/inference: cross-gable/dormer simplified; portal tile roof as slab; warehouse fenestration sparse per evidence.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: U-plan made readable: south residence and north store as separate gabled blocks joined by a lower infill connector with open notch, east warehouse lowered/parapeted with its own openings and door; south temple-front pediment on columns; north plate-glass storefront with sign band; Spanish-tile portal roof. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

East warehouse demoted (2.55 m, plainer parapet, smaller/fewer windows); historic gabled roofs lowered and lightened to pale corrugated metal; south temple-front pediment/entablature enlarged so the U-plan fronts read first. Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — colfax 100003458 Cimarron Mercantile

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/100003458-sheet.jpg, 100003458-render.png) and compared with nomination Section 7 text (cache-nm6/100003458-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/100003458-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 2.5/2/2.5/3/2.5 = 2.50
Verdict: HELD
Largest discrepancy: U-shaped plan of two joined buildings not readable: model is an L/T of main block plus oversized blank east warehouse wing, south temple-front and north storefront lost.
footprintProblem: merged

## Evidence critique
PROVISIONAL IDENTITY SCRUTINY: identity is better than score 32.5 suggests - 7.5m distance and Overture 'Barlow, Sanderson, and Company Stage Office' matches nomination other-name Wells Fargo & Co. Office / stage-office history (Sec.7-8). Accept identity, hold model: portal present but openings distorted, cross-gable/dormer token, east apartment merged into warehouse.
- Massing/roof 2.5: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2.5: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 3: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 2.5: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
U-plan more readable with separate gabled south/north blocks, temple-front, portal and storefront; east warehouse still a long blank-ish wing dominating, roofs oversized grey. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Merged east warehouse wing dominates; U-plan/historic fronts diluted.
footprintProblem: merged

## Re-judge (stage 6)
Warehouse demoted/plainer and temple-front pediment/portal/storefront enlarged, but long wing and pale-grey gabled roofs remain visually dominant vs nomination plan/photos. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Merged east warehouse wing and oversized grey roofs still dominate historic U-plan fronts.
footprintProblem: merged
