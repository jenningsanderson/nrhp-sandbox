---
nrhp_ref: '78001814'
name: St. John's Methodist Episcopal Church
state: new-mexico
county: colfax
city: Raton
address: 17 mi. (27 km) E of Raton on NM 72
gers_id: dd225ecd-617c-475f-90ca-5430597bc8a1
overture_version: 4
status: finished
held_reason: null
lon: -104.20546518
lat: 36.9144835
eave_height_m: 4.0
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001814.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001814.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001814
sculpt: sculpt.py
anchor:
  lon: -104.20546518
  lat: 36.9144835
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dab6de25270d5ac0ca935ade0b754240edcbe37a250d5ac0d6cb4aee0b7542400525bb88250d5ac081a7dab80f754240bc6f2134270d5ac0756feaa80f754240dab6de25270d5ac0ca935ade0b754240
  bbox:
  - -104.2055178
  - 36.9144247
  - -104.2054126
  - 36.9145423
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001814 — St. John's Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos PDF viewed (both elevations, window detail). 1897-98 church 24x36 ft, red sandstone broken-coursed walls, white sandstone quoins and arched window/door trim, three arched 4/4 windows each side with green shutters, arched doorway in north facade, plaque centred under apex, grey-green composition shingle pitched roof, dark green eave trim, concrete foundation/apron.

Nomination availability: Text PDF and Photos PDF both digitized and read/viewed.

## Match decision

Score 90 point-in-footprint, only candidate, 120.4 m2, 12.8x9.1 m outline somewhat larger than nomination 7.3x11.0 m (ML outline). Accepted with size flag.
Chosen primary GERS `dd225ecd-617c-475f-90ca-5430597bc8a1` v4, area 120.4 m²,
sources ['Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-104.20546518, 36.91448350), never the NRHP point (-104.20550592099994, 36.914525981000054).

Identity concerns: strong (point-in-footprint, only candidate, isolated mesa church).

Footprint problem: ML outline larger than nomination dimensions (12.8x9.1 m vs 11.0x7.3 m); model rooted in outline, proportions flagged.

## Model / stages / palette / heights

Frame: u southward at -88.6deg (north entrance facade u=-6.4), v east across 9.1 m.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 4.2 m / total 6.4 m. Eave 4.2 m/total 6.4 m from 24 ft width, pitched roof and photos; no Overture height. Inference flagged.
Gaps/inference: plaque lettering not modelled; quoins as corner blocks; shutters indicated by accent colour only.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: red sandstone walls (saturated stone texture) replacing beige; three tall arched windows per side with green shutters; alternating white quoin blocks instead of corner columns; larger apex plaque; grey-green roof / dark-green trim. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

Church modelled at nomination dimensions (11.0x7.3 m) inside the inflated outline, concrete apron/foundation filling the remainder; roof pitch lowered (total 5.9 m); quoins/shutters/plaque rescaled to the smaller block. Footprint/anchor/GERS unchanged. Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — colfax 78001814 St. John's Methodist Episcopal Church

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/78001814-sheet.jpg, 78001814-render.png) and compared with nomination Section 7 text (cache-nm6/78001814-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/78001814-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 3.5/2.5/2.5/2/2.5 = 2.60
Verdict: HELD
Largest discrepancy: Red sandstone walls rendered plain beige and only ~2 arched windows per side vs three each side with green shutters/white quoins.
footprintProblem: too-big

## Evidence critique
Identity strong point-in-footprint. Outline 12.8x9.1m vs nomination 11.0x7.3m inflates proportions; plaque token, quoins as corner columns.
- Massing/roof 3.5: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2.5: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2.5: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 2: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 2.5: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Red sandstone, three tall arched green-shuttered windows per side, alternating white quoins and apex plaque now match photos well; outline still inflated vs nomination 11.0x7.3m and roof pitch high. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3.5/4/3.5/4/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Footprint too big (12.8x9.1m vs 11.0x7.3m nomination).
footprintProblem: too-big

## Re-judge (stage 6)
Church now at nomination 11.0x7.3m inside outline, lowered roof, red sandstone, three tall arched green-shuttered windows/side, alternating white quoins and apex plaque match photos. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3.5/4/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: Concrete apron still fills inflated outline around correct-size church; green roof tone questionable vs photo.
footprintProblem: too-big
