---
nrhp_ref: '100001882'
name: Casa del Gavilan
state: new-mexico
county: colfax
city: Cimmaron
address: 570 NM 21 S, 5.7 mi. S of Cimmaron
gers_id: 0d013877-075f-4df0-8d4c-e6b020c424f8
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.97705635
lat: 36.43607352
eave_height_m: 4.8
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001882.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001882.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001882
sculpt: sculpt.py
anchor:
  lon: -104.97705635
  lat: 36.43607352
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b000000915ca38a873e5ac002e08e26cd37424056e8cdf2863e5ac002e08e26cd37424056e8cdf2863e5ac06df2a501cd3742408cd3b59b853e5ac06df2a501cd3742408cd3b59b853e5ac03c90ab47d0374240c24b70ea833e5ac03c90ab47d0374240c24b70ea833e5ac09a1ce32fd23742408cd3b59b853e5ac09a1ce32fd23742408cd3b59b853e5ac057f3d203d5374240d925aab7863e5ac057f3d203d537424056e8cdf2863e5ac057f3d203d53742401f115322893e5ac057f3d203d53742401f115322893e5ac00437f7fcd5374240cbf21a608b3e5ac00437f7fcd5374240cbf21a608b3e5ac00a28791ad53742408e194dd38c3e5ac00a28791ad53742408e194dd38c3e5ac0654ba0d2d23742408ff172228b3e5ac0654ba0d2d23742408ff172228b3e5ac0f9669b1bd337424056e8cdf2863e5ac0f9669b1bd337424056e8cdf2863e5ac02b114d45cf374240915ca38a873e5ac02b114d45cf374240915ca38a873e5ac013cf7e49cf374240b49f7bc5893e5ac013cf7e49cf374240b49f7bc5893e5ac07b64181cca374240915ca38a873e5ac07b64181cca374240915ca38a873e5ac002e08e26cd374240
  bbox:
  - -104.9773453
  - 36.4358554
  - -104.9768015
  - 36.4362179
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001882 — Casa del Gavilan

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 read; floor plan, photo key and interior/exterior images in Text PDF viewed (Photos endpoint placeholder). 1912 one-story Pueblo Revival house, white stucco, about 9,300 sq ft around an enclosed courtyard, varying roof heights and multi-level pueblo silhouette, raised parapets, exposed vigas, rounded window openings, eleven mostly tall chimneys, east main entrance and public rooms, north bedroom wing, south kitchen wing, guest house southwest, 1970s porte-cochere at main entrance.

Nomination availability: Text PDF digitized with embedded plan/photos viewed; Photos PDF is a placeholder (not separately digitized).

## Match decision

Matches file had ZERO candidates. Reassigned from same-release Overture dump: main courtyard footprint 751.7 m2 centred about 27 m from NRHP point, only large building within 297 m, 27-point courtyard outline matching floor plan; guest house 199.7 m2 southwest modelled as second FOOTPRINT. Isolation+size+plan evidence.
Chosen primary GERS `0d013877-075f-4df0-8d4c-e6b020c424f8` v1, area 751.7 m²,
sources ['OpenStreetMap']. Anchor = primary footprint ring vertex-mean
(-104.97705635, 36.43607352), never the NRHP point (-104.97696817547885, 36.43626028240328).

Additional footprints modelled (same nomination):
- `87005c89-051f-4bb5-b993-ffe8565ead85` v2, area 199.7 m²

Identity concerns: strong by isolation, size and courtyard plan, but matches-empty/dump reassignment flagged for coordinator.

Footprint problem: courtyard outline is a single ring polygon; modelled as ring masses with courtyard void, parapet heights varied by wing. Guest-house outline simplified to a rectangle.

## Model / stages / palette / heights

Frame: u east, v north (grid axes); main ring masses inside u[-25.9,22.8] v[-24.1,16.0] around courtyard void; guest house centred near (-22.6,-10.9).

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 4.8 m / total 6.2 m. Eave 4.8 m/total 6.2 m at parapets/chimneys from one-story pueblo form and images; no Overture height for main house. Inference flagged.
Gaps/inference: eleven chimneys reduced to eight modelled; vigas indicated on east facade only; interior courtyard elevations follow exterior rhythm.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: pyramidal-hip-reading slabs replaced by flat roofs inset behind raised white-stucco parapets at varied heights; white stucco wall colour; eleven chimneys; exposed viga rows on three elevations; larger flat-roof porte-cochere; denser rounded openings. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

White stucco lightened to near-white (read tan) with pale flat roofs; rounded openings enlarged and densified on all wings including guest house; viga ends chunkier and denser on four elevations; porte-cochere enlarged with parapeted roof slab and viga row. Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — colfax 100001882 Casa del Gavilan

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/100001882-sheet.jpg, 100001882-render.png) and compared with nomination Section 7 text (cache-nm6/100001882-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/100001882-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 2.5/2/2/2/3 = 2.30
Verdict: HELD
Largest discrepancy: Flat-parapet multi-level Pueblo Revival silhouette replaced by pyramidal hip roofs on every wing; white stucco rendered beige.
footprintProblem: merged

## Evidence critique
Courtyard ring and guest house present but openings sparse/irregular, vigas token, 8 of 11 chimneys, porte-cochere barely readable. Identity strong by isolation/courtyard plan.
- Massing/roof 2.5: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 2: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 3: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Flat roofs behind raised parapets at varied heights replace pyramidal hips; courtyard ring, chimneys and porte-cochere present. Stucco still reads tan not white, openings sparse/tiny, vigas barely visible. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3.5/2.5/2.5/3/3 = 2.90
Verdict: HELD
Largest discrepancy: Sparse tiny openings and tan-not-white stucco; vigas/porte-cochere token.
footprintProblem: merged

## Re-judge (stage 6)
Near-white stucco and pale flat parapeted roofs now read correctly, courtyard ring and denser rounded openings on all wings; guest-house/merged outline unchanged. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3.5/3/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Openings still tiny/dark and vigas/porte-cochere token at footprint scale.
footprintProblem: merged
