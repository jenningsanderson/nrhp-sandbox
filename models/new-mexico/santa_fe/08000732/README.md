---
nrhp_ref: 08000732
name: El Zaguan
state: new-mexico
county: santa_fe
city: Santa Fe
address: 545 Canyon Rd.
gers_id: 0f4c4179-00e4-49c0-9502-af1bd0e7c3d5
overture_version: 3
status: finished
held_reason: null
lon: -105.92970216500001
lat: 35.68221231
eave_height_m: 3.7
total_height_m: 4.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000732.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000732.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000732
sculpt: sculpt.py
anchor:
  lon: -105.92970216500001
  lat: 35.68221231
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001500000065694c2d807b5ac0276c9ad255d741401b498270857b5ac0444bc39558d7414068565b56867b5ac0887a0b3554d74140f8167bd4847b5ac08e6b8d5253d74140febf4582847b5ac02e5d1cf054d74140930f8b62837b5ac0226de34f54d74140b1b26c9c837b5ac06a6798da52d74140ba17f3ce7c7b5ac037a8fdd64ed741408b9356d77c7b5ac0c6aa9c514ed7414091c9f32a7c7b5ac0debe58294ed741403e867df17b7b5ac0439836774fd741408b20297d7c7b5ac0b39597fc4fd7414091c9f32a7c7b5ac0d66542dd51d74140a273c8177e7b5ac05353dc0253d741404ea37f387e7b5ac04d96a47c52d74140eef3ce577f7b5ac05886dd1c53d741406583f1787f7b5ac09a8f108a52d74140d635ff54817b5ac0ff68eed753d74140536eec23817b5ac0f8776cba54d741405fc0817f807b5ac0d573774254d7414065694c2d807b5ac0276c9ad255d74140
  bbox:
  - -105.9300743
  - 35.6820728
  - -105.9294399
  - 35.6823909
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
  sculptor_agent: null
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000732 — El Zaguan

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

One-story Territorial adobe, long linear facade over 150ft along north side of Canyon Road, prominent red-brick parapets/coping varying 2-8 courses, light-pink plaster wall mass, tall shuttered turquoise wood windows (9/6, 2/2, casements), bull-nosed door/window openings, entry patio and zaguan passage near west end, west porch. Photos 1,5 viewed (Canyon Rd facade, zaguan).

Nomination availability: Text digitized and read (Section 7); Photos digitized and viewed. Mapillary not used.

## Match decision

Chosen GERS `0f4c4179-00e4-49c0-9502-af1bd0e7c3d5` v3, score 25.0, dist 163.9 m,
area 697 m², sources OpenStreetMap, Microsoft ML Buildings.
REASSIGNED by name/address: top candidate 4f61d816 (2090m2, 13.7m, score 26.3) at NRHP point rejected - point is ~190m south of 545 Canyon Rd; chosen second 0f4c4179 named 'El Zaguan' (name-sim 1.00), 697m2, 163.9m from displaced point, 60m long axis matching 150ft+ facade on Canyon Road. Anchor unverified due displaced NRHP point.
Anchor = footprint ring vertex-mean (-105.92970216500001, 35.68221231), never the NRHP point
(-105.92899989699998, 35.68049802100006).

## Model / stages / palette / heights

1. Massing: Long linear one-story adobe block on Canyon Road axis. Envelope 55.6×19.1 m at 151° in footprint frame, centre offset (3.8,1.3) from anchor.
2. Openings/features: Tall shuttered windows and bull-nosed doors.
3. Refinement: Brick parapet band, turquoise shutters, gate wall.

Heights eave 3.7 m / total 4.2 m: One-story from Section 7; Overture height 3.58m consistent.
Gaps/inference: Rambling rear plan/garages simplified to main linear block plus rear wing; picket fence/garden omitted.

## Stage 5 fix (judge round)

Candidate is now `rounds/stage-5.gltf` (= `candidate.gltf`), addressing the
independent judge's largest discrepancy. Brick parapet/coping now reads (brick roof/parapet colour + thick band), zaguan passage with bull-nosed arch at west end, west porch on posts, regular turquoise shutter pairs and brick lintels on tall windows; light-pink plaster wall explicit.
Materials: `write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5)`,
so every material carries an explicit `baseColorFactor` (wall no longer
texture-only). FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting
independent re-judge; no scores claimed here.

## Stage 6 fix (judge round)

Candidate is now `rounds/stage-6.gltf` (= `candidate.gltf`), addressing the
stage-5 judge's largest discrepancy: ROOF pale flat [0.74,0.68,0.60]; brick confined to trim parapet/coping/lintels/canales with stepped 2-8-course parapet segments; turquoise shutters retained.
Materials: `stage=6` with explicit `baseColorFactor` written for every
material (wall/roof/trim/accent = WALL/ROOF/TRIM/ACCENT in `sculpt.py`).
FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting independent
re-judge; no scores claimed here.

## Judge reviews

# Independent judge — 08000732 El Zaguan (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`08000732-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 3.5/3/2.5/3/3.5 = 3.10
Verdict: HELD
Largest discrepancy: Red-brick parapet/coping, zaguan passage and west porch do not read; tall shuttered windows are token
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Long linear Canyon Road mass matches the 150 ft+ facade and named 'El Zaguan' footprint (697 m2) despite displaced NRHP point; turquoise accent is correct. Light-pink plaster, prominent brick parapets, bull-nosed openings and the entry patio/zaguan are missing or barely visible.

## Re-judge (stage 5)
Candidate == stage-5; render vs contact photos. Zaguan arch, west porch, turquoise shutter pairs and brick lintels now read on long Canyon Road mass; pink plaster explicit. Brick colour now covers whole roof slab, not just parapet/coping.
Re-judge scores: 3.5/3.5/3.5/2.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Saturated brick-red roof slab overstates brick parapet/coping
footprintProblem: none

## Re-judge (stage 6)
Candidate == stage-6; render vs contact photos. Pale flat roof now correct, brick confined to stepped parapet/coping/lintels/canales, turquoise shutters, zaguan/porch mass and long Canyon Road form read (az125/305); porch posts detach slightly at az35.
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: West porch/zaguan detail small and posts detach at some azimuths
footprintProblem: none
