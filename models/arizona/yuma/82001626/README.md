---
nrhp_ref: '82001626'
name: Brown House
state: arizona
county: yuma
city: Yuma
address: 268 S. 1st Ave.
gers_id: 4f26b596-3e1e-4a29-ae99-efbaf5f6c651
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62112514
lat: 32.72226422
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001626.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001626.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001626
sculpt: sculpt.py
anchor:
  lon: -114.62112514
  lat: 32.72226422
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000af377bb1c1a75cc0121d5d00755c40401f3240fdc2a75cc000e07dfa745c404037740ef9c2a75cc06c883b28725c404091d9b4adc1a75cc07ec51a2e725c404091d9b4adc1a75cc0319e9cfc715c4040ce59fa2bbfa75cc0c0588407725c404003fa8e2bbfa75cc07e3be4c1715c4040dac29899bea75cc03d7a68c4715c40400442469bbea75cc06036a6cc725c40400fd65af3bea75cc036b7f8ca725c40402d3421f7bea75cc006419138755c40407997e6b1c1a75cc0e2c6d22c755c4040af377bb1c1a75cc0121d5d00755c4040
  bbox:
  - -114.6212762
  - 32.7222216
  - -114.6210083
  - 32.7223273
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001626 — Brown House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, front elevation from east)

1893 one-story brick cottage, rectangular plan 35x65 ft, symmetrical about long axis, main building front + rear kitchen/dining + enclosed breezeway, shed-roof porch across full front facade, main roof truncated hip with attached gables centred front and sides, elevated site. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `4f26b596-3e1e-4a29-ae99-efbaf5f6c651` v2, score 39.6, dist 0.4 m,
area 246.4 m², sources OpenStreetMap, Microsoft ML Buildings.
Score 39.6, dist 0.4 m, area 246.4 m2; footprint 25.1x11.7 m vs documented 19.8x10.7 m incl. porch/rear elements, width convergence good. Note rival claim: same GERS is 2nd candidate for Methodist Episcopal Church (82001645) south-adjacent lot; assigned here by distance/address sequence 248/256/268/281 S 1st Ave. Identity probable. Margin vs next candidate score: 12.4.
Anchor = footprint ring vertex-mean (-114.62112514, 32.72226422), never the NRHP point
(-114.62100474299996, 32.722245058000055).

## Model / stages / palette / heights

1. Massing: modelled walls u -13.0..8.5 m (east), v -5.5..6.0 m (north) about the
   anchor, front east; main block with truncated hip, front/side centre gablets, full-width shed porch east, lower rear kitchen block west.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): attached centre gables rebuilt as intersecting gable roofs in the front/side facade planes with ventilators (not dormers); rear block shortened toward the documented 65 ft plan, rear door on the modelled wall, brick colour deepened and written as baseColorFactor, unevidenced chimney removed. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 3.6 m / total 6.0 m: One story + truncated hip from sheet/photo; Overture height 6.1 m consistent with total.
Palette WALL [0.5, 0.26, 0.18, 1], ROOF [0.36, 0.33, 0.31, 1], ACCENT [0.22, 0.24, 0.26, 1], texture brick,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001626 (independent, az2-2 Yuma)

Scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: Footprint/model length (25.1 m) exceeds the documented 35x65 ft (10.7x19.8 m) plan, stretching the truncated-hip massing.
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001626-Text.txt / img/82001626-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001626.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: Full-width shed porch and rear block are present, but attached centre gables read as oversized dormers, brick walls render washed tan rather than brick, and openings are sparse/twisted. Detail check: no signage/statue issue; gablet silhouette and brick colour are the regressions to fix.

## Re-judge (stage-5, independent)

Final scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: Model/footprint length still exceeds the documented 35x65 ft plan, stretching the truncated-hip massing despite the shortened rear block.
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001626-Text.txt / img/82001626-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: Brick colour now reads as brick, full-width shed porch and rear block are present, and centre gables sit in the facade planes with ventilators rather than as dormers. They remain small/triangular in the render, openings are bowtie-twisted, and the long low massing is more elongated than the photo.
Regression check: Unevidenced chimney removed and gablets rebuilt per evidence, no added ornament; panelization bowties are a render regression vs stage-3, window rhythm itself is more regular.
