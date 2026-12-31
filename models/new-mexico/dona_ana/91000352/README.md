---
nrhp_ref: '91000352'
name: Hadley--Ludwick House
state: new-mexico
county: dona_ana
city: Las Cruces
address: 2640 El Paseo
gers_id: 414e10b1-f44c-486d-9d97-a1484e0008f1
overture_version: 2
status: finished
held_reason: null
lon: -106.7622298
lat: 32.28323285
eave_height_m: 7.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000352.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000352.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000352
sculpt: sculpt.py
anchor:
  lon: -106.7622298
  lat: 32.28323285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000b907d792c4b05ac0d4a304583f24404071f9b42fc5b05ac08a2d4ec642244040a631b500c8b05ac050a50b5641244040649e4b27c8b05ac0e4784f2f42244040e71da7e8c8b05ac0492a53cc4124404028b110c2c8b05ac0b5560ff3402440402e6e4848c9b05ac09db81caf402440405d65129ac9b05ac00e5421794224404045060319cbb05ac097f5acb5412440405d1d5b2acab05ac0db10887c3c244040b907d792c4b05ac0d4a304583f244040
  bbox:
  - -106.7623961
  - 32.2830959
  - -106.7619979
  - 32.2832878
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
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

# 91000352 — Hadley--Ludwick House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 read; photo log in Text PDF (west main facade, north/east partial, apartment/garage south/north/west) — Photos PDF not digitized. 1907 2.5-story Colonial Revival yellow brick house, side-gable asphalt roof, finished attic/basement, full-width full-height two-story porch/balcony 1939 covering west main facade on four square pine posts with white railing, symmetrical three-bay facade with centre doors each story and a window each side, three hip-roofed dormers, stone lug sills, flat/segmental brick lintels; rear garage/apartment red brick 1939 with side-gable roof and two-story porch mirroring house. Two contributing buildings.

Nomination availability: Text PDF digitized and read incl. photo log; Photos PDF not yet digitized (placeholder).

## Match decision

Score 90 point-in-footprint, 467.2 m2, Overture name 'Cutter Gallery' (renamed); outline merges main house west and rear garage/apartment east. Both contributing buildings modelled inside outline.
Chosen primary GERS `414e10b1-f44c-486d-9d97-a1484e0008f1` v2, area 467.2 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-106.76222980, 32.28323285), never the NRHP point (-106.76222197299995, 32.28324204200004).

Identity concerns: strong (point-in-footprint, renamed name); internal split between house/garage approximated from outline step.

Footprint problem: merged outline of house + rear garage/apartment + porches; modelled as two explicit masses with porches.

## Model / stages / palette / heights

Frame: u ENE at 16.7deg (west main facade u=-14.3, rear garage east to u=19.3), v NNW; main house u[-14.3,-2.0] v[-11.5,6.9], garage u[2.4,19.3] v[-11.5,0.6].

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 7.0 m / total 9.2 m. Eave 7.0 m/total 9.2 m from 2.5-story form; Overture height 6.06 m flagged as low.
Gaps/inference: porch railing/posts simplified; dormer hips as gables; garage porch simplified.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: yellow-brick house vs red-brick (accent) garage/apartment, both replacing beige; symmetrical three-bay facade windows at full scale; garage porch raised to two stories with upper columns/rail/roof mirroring house; dormers/porch kept. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — dona_ana 91000352 Hadley--Ludwick House

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/91000352-sheet.jpg, 91000352-render.png) and compared with nomination Section 7 text (cache-nm6/91000352-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/91000352-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 3.5/3/3.5/2.5/3 = 3.10
Verdict: HELD
Largest discrepancy: Yellow brick house and red brick garage/apartment both beige; symmetrical three-bay facade windows sparse, garage two-story porch reduced to one story.
footprintProblem: merged

## Evidence critique
Both contributing buildings, side-gable roofs, two-story west porch/balcony and dormers present; identity point-in-footprint. Railing/posts simplified, merged outline split approximated.
- Massing/roof 3.5: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 3: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 3.5: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 2.5: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 3: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Yellow-brick house vs red-brick garage/apartment, symmetrical three-bay facade at full scale, garage porch raised to two stories mirroring house, dormers; some blank gable ends, merged outline split approximated. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 4/3.5/4/3.5/3 = 3.60
Verdict: PASS
Largest discrepancy: Blank gable ends; merged outline split approximated.
footprintProblem: merged
