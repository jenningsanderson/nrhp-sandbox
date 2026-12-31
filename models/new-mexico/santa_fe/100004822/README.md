---
nrhp_ref: '100004822'
name: Nordfeldt, B. J. O. and Margaret Doolittle, House
state: new-mexico
county: santa_fe
city: Santa Fe
address: 460 Camino de las Animas
gers_id: ddbb45bd-dfa2-479f-8f5c-2bce69c0ef8c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.93492417894737
lat: 35.676863910526315
eave_height_m: 3.7
total_height_m: 4.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004822.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004822.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004822
sculpt: sculpt.py
anchor:
  lon: -105.93492417894737
  lat: 35.676863910526315
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000140000003ada2736d57b5ac0cb7ad6daa0d641408dc17927d57b5ac0ef3c4c56a0d64140c37bb372d47b5ac09062258ba0d6414099130f83d47b5ac0fb5a971aa1d6414034d8d479d47b5ac0b9991b1da1d6414070946181d47b5ac07e39b35da1d64140cf126404d47b5ac013279c82a1d64140282a1bd6d47b5ac0d3c2c0cea8d64140d43c9171d67b5ac0f17f4754a8d6414086151340d67b5ac0f85c5c99a6d64140f7fb6ab3d67b5ac0b76dce77a6d64140ebeef08dd77b5ac05e0e6036a6d641409ede7b6ed77b5ac02e1a321ea5d64140b01ef7add67b5ac0b7fd3c57a5d641400f10278bd67b5ac09a18dc20a4d641403f66b15ed67b5ac0e811482ea4d64140f2272a1bd67b5ac00c7ed1d4a1d641405df28986d67b5ac0f50df1b4a1d6414086432564d67b5ac096671481a0d641403ada2736d57b5ac0cb7ad6daa0d64140
  bbox:
  - -105.9350314
  - 35.6767681
  - -105.9348155
  - 35.6770266
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004822 — Nordfeldt, B. J. O. and Margaret Doolittle, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Nomination not digitized at NPS; secondary nomination text (DocsLib copy) read: one-story Spanish Pueblo Revival adobe, cement stucco rounded corners, recessed entrance portal on posts/corbels with coved ceiling, large sash-and-casement windows, flat roof drained by canales, irregular plan, dining/kitchen/living north end and three bedrooms south, carved lintels/corbels/doors, garage and stone walls, terraced site above Camino de las Animas.

Nomination availability: Text+Photos not digitized at NPS (placeholder PNG response); secondary nomination copy read via web search. Mapillary not used.

## Match decision

Chosen GERS `ddbb45bd-dfa2-479f-8f5c-2bce69c0ef8c` v2, score 90.0, dist 0.0 m,
area 322 m², sources OpenStreetMap, Microsoft ML Buildings.
Chosen top GERS, score 90.0 point-in-footprint, 322m2. No reassignment.
Anchor = footprint ring vertex-mean (-105.93492417894737, 35.676863910526315), never the NRHP point
(-105.93484799999999, 35.676908000000026).

## Model / stages / palette / heights

1. Massing: One-story irregular adobe mass, flat roof. Envelope 25.1×17.2 m at 90° in footprint frame, centre offset (3.7,-0.1) from anchor.
2. Openings/features: Large sash/casement windows, recessed entry.
3. Refinement: Entrance portal posts/roof, three fireplace chimneys.

Heights eave 3.7 m / total 4.2 m: One-story from secondary nomination text; Overture height 2.95m low, parapet height from form.
Gaps/inference: No photos viewed; bay rhythm inferred from large-window description; terraces/garage omitted; carved woodwork not modelled.

## Stage 5 fix (judge round)

Candidate is now `rounds/stage-5.gltf` (= `candidate.gltf`), addressing the
independent judge's largest discrepancy. Recessed entrance portal rebuilt at scale (posts, beam, corbels), canales, carved lintels in regular rhythm, rounded corner cylinders, parapet mass; pale flat roof. Evidence remains secondary (nomination not digitized).
Materials: `write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5)`,
so every material carries an explicit `baseColorFactor` (wall no longer
texture-only). FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting
independent re-judge; no scores claimed here.

## Stage 6 fix (judge round)

Candidate is now `rounds/stage-6.gltf` (= `candidate.gltf`), addressing the
stage-5 judge's largest discrepancy: south bedroom wing demoted, stepped parapets, canales/viga ends, recessed portal bay, large windows at scale; nomination/photos still not digitized, openings inferred from secondary text.
Materials: `stage=6` with explicit `baseColorFactor` written for every
material (wall/roof/trim/accent = WALL/ROOF/TRIM/ACCENT in `sculpt.py`).
FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting independent
re-judge; no scores claimed here.

## Judge reviews

# Independent judge — 100004822 Nordfeldt, B. J. O. and Margaret Doolittle, House (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`100004822-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 3.5/3/3/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: No digitized nomination/photos; recessed portal and carved detail are token
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
One-story irregular adobe mass on a point-in-footprint 322 m2 trace with portal strip and canales/chimney ticks. Rounded corners, coved portal ceiling, carved lintels/doors and terraced setting do not read; evidence is secondary text only, so openings are partly invented.

## Re-judge (stage 5)
Candidate == stage-5; render only, nomination/photos not digitized in cache-nm11 (secondary text). Recessed portal at scale, canales, carved lintels, rounded corners and parapet now read (az215). Openings partly inferred without photos; plain roof slab dominates.
Re-judge scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: No digitized nomination/photos; openings inferred from secondary text
footprintProblem: none

## Re-judge (stage 6)
Candidate == stage-6; render only, nomination/photos not digitized in cache-nm11 (secondary text). Demoted south wing, stepped parapets, canales/viga ends, recessed portal and large windows now read, but openings remain inferred without photos and roof slab dominates.
Re-judge scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: No digitized nomination/photos; openings inferred from secondary text
footprintProblem: none
