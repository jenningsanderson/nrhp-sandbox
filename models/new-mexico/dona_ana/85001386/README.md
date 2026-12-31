---
nrhp_ref: '85001386'
name: Our Lady of Purification Catholic Church
state: new-mexico
county: dona_ana
city: Dona Ana
address: Camino Real and 2nd St.
gers_id: 59dcefce-a060-40b4-8f54-7968a039382c
overture_version: 2
status: finished
held_reason: null
lon: -106.8170339
lat: 32.3871619
eave_height_m: 5.0
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001386.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001386.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001386
sculpt: sculpt.py
anchor:
  lon: -106.8170339
  lat: 32.3871619
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000c8d0b1834ab45ac0db3d2fcb8d31404046b0164449b45ac01e392dd38a31404099b10d8148b45ac05f3c28cd8b3140403f4c67cc49b45ac0a5c810b68e314040ab025a5f49b45ac0e641d5438f314040ce1d58e949b45ac05d2a8073903140407ba933524ab45ac0c8b260e28f314040c82cd6cb4ab45ac0d42cd0ee9031404009d4ac7d4bb45ac0da1d520c903140406952af004bb45ac0fe277ff78e314040c2f638784bb45ac076ba3d528e314040b0181af44ab45ac0edc2c5408d314040c8d0b1834ab45ac0db3d2fcb8d314040
  bbox:
  - -106.8171076
  - 32.3870491
  - -106.8169253
  - 32.3872355
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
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

# 85001386 — Our Lady of Purification Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos PDF viewed (facade/tower, side elevation). Mid-19th-century adobe cruciform church, thick walls, originally flat viga/latilla roof, undulating parapet with dentil brick coping added 1920s, metal cross replacing small bell tower, two nichos in facade, large poured-concrete bell tower on east side c.1930, 6/6 windows, stone/cinder buttresses at transept corners and rear, twin-leaf entrance with small window above; 74.5 ft long, 23 ft nave, 40.5 ft transept.

Nomination availability: Text PDF and Photos PDF both digitized and read/viewed.

## Match decision

Top candidate score 57.3, dist 3.9 m, 141.2 m2, Overture name 'Our Lady of Purification Catholic Church Historic Site', cruciform outline 21.9x11.6 m fitting nomination dimensions. Larger named modern church northwest rejected. Accepted.
Chosen primary GERS `59dcefce-a060-40b4-8f54-7968a039382c` v2, area 141.2 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-106.81703390, 32.38716190), never the NRHP point (-106.81696317799998, 32.38722650700004).

Identity concerns: strong (name, distance, cruciform dimension agreement); long axis NE-SW in outline although text says faces south, facade placed at southeast end per outline/photos.

Footprint problem: cruciform outline modelled as nave+transept+rear masses; bell tower merged at east edge, modelled explicitly.

## Model / stages / palette / heights

Frame: u SE at -54.4deg along nave (south facade u=13.5, rear u=-8.3), v NE; transept u[-4.1,1.1] v[-5.9,5.7], bell tower east side near facade.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 5.0 m / total 9.5 m. Eave/parapet 5.0 m, total 9.5 m at bell tower/cross, from photos and Overture height 5.33 m for nave; tower height inference.
Gaps/inference: undulating parapet/dentil coping simplified to blocks; nichos as shallow arches.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: sloped roofs replaced by flat viga roofs behind parapets on nave/transept/rear; undulating facade parapet with dentil coping modelled as scalloped blocks; viga ends and facade nichos; white adobe; bell tower/cross/buttresses kept. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — dona_ana 85001386 Our Lady of Purification Catholic Church

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/85001386-sheet.jpg, 85001386-render.png) and compared with nomination Section 7 text (cache-nm6/85001386-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/85001386-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 3.5/3/3/3/4 = 3.30
Verdict: HELD
Largest discrepancy: Undulating parapet with dentil coping and flat viga roof replaced by sloped roofs; facade nichos/undulation not readable.
footprintProblem: merged

## Evidence critique
Cruciform plan, east bell tower, crosses and buttresses match photos/dimensions; identity strong. 6/6 windows sparse, adobe beige.
- Massing/roof 3.5: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 3: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 3: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 3: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 4: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Flat viga roofs behind parapets, undulating scalloped facade parapet with dentil coping, nichos, viga ends, bell tower/cross/buttresses, cruciform plan; windows sparse, adobe grey-beige. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 4/3/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: Sparse windows; adobe reads grey-beige not white.
footprintProblem: merged
