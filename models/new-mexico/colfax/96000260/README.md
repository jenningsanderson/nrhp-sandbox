---
nrhp_ref: '96000260'
name: Raton Armory
state: new-mexico
county: colfax
city: Raton
address: 901 S. 3rd St.
gers_id: bfda4198-9d81-4537-b552-b205ec5d64c9
overture_version: 2
status: finished
held_reason: null
lon: -104.4437072
lat: 36.89239422
eave_height_m: 7.0
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000260.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000260.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000260
sculpt: sculpt.py
anchor:
  lon: -104.4437072
  lat: 36.89239422
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000002064b4e9631c5ac026ca390c417242409df529c7641c5ac0a389c10d42724240af8e2d15651c5ac09799886d417242403d1867c2651c5ac00f46ec13407242404348cca2661c5ac063c0481e3e724240c6b656c5651c5ac034fa2c2a3d72424043797a00661c5ac0b1bfec9e3c72424002a4912a651c5ac0ac787eac3b724240844bc79c671c5ac09dc3109436724240bf7a81fe671c5ac0434afd06377242400c885ae4681c5ac091ed7c3f35724240bf32ca8e681c5ac0986835c934724240e897d244691c5ac0ec6cc83f33724240dc627e6e681c5ac099fedb1b32724240b3cf6394671c5ac0aa07718a33724240fbf72a43661c5ac0cfb5792d3272424003098a1f631c5ac07280aa1b397242401c6b35da601c5ac0794952883672424070896d9c5e1c5ac07160cd5c3b724240a3a190ae631c5ac02c877192417242402064b4e9631c5ac026ca390c41724240
  bbox:
  - -104.4439251
  - 36.8921542
  - -104.4432746
  - 36.8926408
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000260 — Raton Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos PDF viewed (east gym facade, north foyer entries, south office wing). 1941 WPA armory, one-story plus basement, reinforced concrete, concrete walls with large window bays, barrel-vault roof in rolled asphalt, north foyer with stepped flat roof and three recessed entries, south office wing with stepped flat roof, parapet and concrete coping forming T-plan leg, faces S. 3rd St. with east side exposed basement, five large concrete piers dividing gym window bays, glass-block windows, chimney midway on south side, grey painted scored concrete, string course below parapet. Nomination title: Raton Convention-Recreation Center, built as Raton Armory.

Nomination availability: Text PDF and Photos PDF both digitized and read/viewed.

## Match decision

REASSIGNED to Overture-named 'Raton Convention Center' 1,354.6 m2, dist 25.3 m, T-plan outline; nomination title/current gymnasium-convention use confirms identity. Nearest unnamed 742.2 m2 warehouse east rejected.
Chosen primary GERS `bfda4198-9d81-4537-b552-b205ec5d64c9` v2, area 1354.6 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-104.44370720, 36.89239422), never the NRHP point (-104.44310141399995, 36.89262138400005).

Identity concerns: strong by Overture name, T-plan and nomination title; reassignment flagged.

Footprint problem: T-plan outline modelled as gym + foyer + office masses; barrel vault approximated by five stepped slabs (no vault primitive), labelled.

## Model / stages / palette / heights

Frame: u NE at 52.8deg, v NW; gym block u[6.7,27.0] v[-27.8,6.8], foyer/office leg west to u=-30.1, north entries at v=12.7.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 7.0 m / total 8.9 m. Gym eave 7.0 m/total 8.9 m at barrel vault crown, foyer/office 4.8-5.2 m, from form/photos; Overture height 5.13 m flagged as low for gym.
Gaps/inference: barrel vault stepped approximation; glass block as plain windows; scored concrete not modelled.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: five sawtooth slabs replaced by a smooth segmented barrel vault; foyer/office flat roofs behind parapets with stepped foyer tier; five glass-block bays with coursing between concrete piers; three recessed entries with lintel frames; grey scored concrete. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

Removed the stray floating wireframe rectangle: it was the string-course band drawn as one rectangle spanning the empty southwest corner; now separate bands on foyer and office wing only. Chimney enlarged to full scale, office west windows and coping added, concrete lightened. Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — colfax 96000260 Raton Armory

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/96000260-sheet.jpg, 96000260-render.png) and compared with nomination Section 7 text (cache-nm6/96000260-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/96000260-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 2.5/2.5/2.5/3/3.5 = 2.80
Verdict: HELD
Largest discrepancy: Barrel-vault gym roof rendered as five sawtooth stepped slabs; north foyer three recessed entries and five-pier glass-block bays not readable.
footprintProblem: none

## Evidence critique
Identity strong by 'Raton Convention Center' name/T-plan. Grey concrete beige, chimney/office wing token.
- Massing/roof 2.5: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2.5: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2.5: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 3: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 3.5: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Smooth segmented barrel vault, five glass-block bays between piers, three recessed entries, grey concrete; stray thin wireframe-like rectangle artifact floats beside foyer in two azimuths (regression). Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Floating wireframe artifact beside foyer; chimney/office token.
footprintProblem: none

## Re-judge (stage 6)
Floating wireframe artifact removed (separate string-course bands), smooth segmented barrel vault, five glass-block bays between piers, three recessed entries, full-scale chimney, grey concrete. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Chimney/office detail still simplified vs photos.
footprintProblem: none
