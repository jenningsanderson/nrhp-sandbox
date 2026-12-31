---
nrhp_ref: '14000444'
name: Jones, Frank and Amelia, House
state: new-mexico
county: dona_ana
city: La Mesa
address: 18000 Castillo Rd.
gers_id: fc0b6297-7f5b-49c2-8f5a-6890e4ad0875
overture_version: 4
status: finished
held_reason: null
lon: -106.71637162
lat: 32.14483246
eave_height_m: 3.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000444.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000444.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000444
sculpt: sculpt.py
anchor:
  lon: -106.71637162
  lat: 32.14483246
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000054347b45dcad5ac0656f29e78b1240400669215cdcad5ac0e4f8a1d288124040bb229d26d8ad5ac0d8648d7a8812404068244223d8ad5ac0baa706f588124040bb6a5496d7ad5ac02bed1eea88124040562f1a8dd7ad5ac09cd0da238a1240408066101fd8ad5ac0bf4a992f8a124040866bff14d8ad5ac059db148f8b12404054347b45dcad5ac0656f29e78b124040
  bbox:
  - -106.7165747
  - 32.14479
  - -106.7162812
  - 32.1448945
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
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

# 14000444 — Jones, Frank and Amelia, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 read; exterior photos in Text PDF viewed (Photos PDF not digitized). c.1904 one-story adobe stucco house, 33x63 ft, high hip metal roof, front porch spanning the west facade with shed roof, cedar posts with corbel caps and flagstone floor, single-leaf Victorian door flanked by a large 2/2 window, south elevation with four 2/2 windows, a door and small bathroom window, large windows about 32 in x 6 ft, lava-rock foundation, brown stucco in photos.

Nomination availability: Text PDF digitized with embedded exterior photos viewed; Photos PDF not yet digitized (placeholder).

## Match decision

Score 90 point-in-footprint, 259.5 m2 including porch/east addition; 27.4x10.4 m extents fit 63 ft house plus porch. Accepted.
Chosen primary GERS `fc0b6297-7f5b-49c2-8f5a-6890e4ad0875` v4, area 259.5 m²,
sources ['Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-106.71637162, 32.14483246), never the NRHP point (-106.71641623899995, 32.144830554000066).

Identity concerns: strong (point-in-footprint).

Footprint problem: porch and east addition merged into outline; porch modelled outside west wall, east addition as lower flat mass.

## Model / stages / palette / heights

Frame: u east at -2.7deg (west front/porch at u=-18.9, east addition to u=8.5), v north across 10.4 m.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 3.4 m / total 5.2 m. Eave 3.4 m/total 5.2 m; total agrees with Overture height 5.27 m, eave from photo proportion.
Gaps/inference: corbel caps and flagstone simplified; foundation band only.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: south elevation four large 2/2 windows plus door and bathroom window at full scale; east addition hip-roofed with windows/door on three sides instead of blank cube; brown stucco; porch corbel caps; lava-rock foundation band kept. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

Porch made distinct from the outline: deeper, square cedar posts with corbel caps, shed-roof fascia, flagstone floor with joints; lava-rock foundation band with individual blocks; east addition demoted slightly. Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — dona_ana 14000444 Jones, Frank and Amelia, House

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/14000444-sheet.jpg, 14000444-render.png) and compared with nomination Section 7 text (cache-nm6/14000444-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/14000444-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 3.5/2.5/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: South elevation four large 2/2 windows plus door reduced to sparse small openings; east addition as blank cube.
footprintProblem: merged

## Evidence critique
High hip metal roof, west porch on posts and brown stucco read well; identity point-in-footprint. Corbel caps/flagstone/lava-rock foundation simplified, porch merged into outline.
- Massing/roof 3.5: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2.5: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 3: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 3: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 3: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
South four large windows plus door, east addition hip-roofed and fenestrated on three sides, brown stucco, porch with corbel caps, lava-rock band; porch merged into outline, flagstone detail simplified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Porch merged into outline; foundation/flagstone simplified.
footprintProblem: merged

## Re-judge (stage 6)
Porch distinct with deeper square cedar posts/corbel caps, shed fascia and jointed flagstone floor; lava-rock band with blocks, brown stucco, south windows/door and fenestrated east addition. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 4/3.5/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: Porch/foundation still merged into outline and flagstone simplified.
footprintProblem: merged
