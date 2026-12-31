---
nrhp_ref: '100003031'
name: Pond-Kelly House
state: new-mexico
county: santa_fe
city: Santa Fe
address: 535 E Palace Ave.
gers_id: ad6d96ab-5bd2-41bf-9bf9-212106fefa93
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.9283043
lat: 35.68569481666667
eave_height_m: 7.5
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003031.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003031.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003031
sculpt: sculpt.py
anchor:
  lon: -105.9283043
  lat: 35.68569481666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004150c9946a7b5ac00bb5a679c7d7414064f5fd8a6b7b5ac0d8c7f951c3d741408fc8d2e2677b5ac05665df15c1d741403ccd1319677b5ac0d1329c7cc4d7414089d4b48b697b5ac08333f8fbc5d74140b82a3f5f697b5ac0a69311bcc6d741404150c9946a7b5ac00bb5a679c7d74140
  bbox:
  - -105.9284389
  - 35.68558
  - -105.9281676
  - 35.685775
publishable: false
footprint_problem: split
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: f3348c60-2df9-427b-8268-8b02445d482f
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003031 — Pond-Kelly House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1925 Meem & McCormick Spanish Revival split-level house, rectangular east-west axis set back ~150 ft north of E. Palace Ave. into a steep hill, four floor levels. West end one-story horizontal slab (living room with French doors to south terrace, library/kitchen); east end vertical slab with basement garage and two bedroom floors above, east facade with shiplap half-timber-pattern double garage door, red sandstone stairs, iron handrail. Beige/white stucco, sharp corners, brick coping and brick dentil cornice, flat roofs, tall chimney, wood double-hung/casement windows, masonry wall and garden pavilion south on lawn (structures), guest apartment behind/north of main house (second contributing building). Nomination aerial (p.29) shows main roof north of lawn within red boundary, driveway east. Photos 1-14 viewed in Text PDF (main/west/east facades, terrace, pavilion, guest apartment, dentil cornice, handrail).

Nomination availability: Nomination Text digitized and read (Section 7, figures, aerial, 22 photos embedded); separate Photos PDF not digitized (150x90 placeholder image). Mapillary not used.

## Match decision

Chosen GERS ad6d96ab-5bd2-41bf-9bf9-212106fefa93 v2 (OpenStreetMap+Microsoft ML), score 19.3, dist 20.7 m, area 289.9 m2, height 3.98 m. Top candidate 73344c67 (score 19.3, 330 m2, h5.55) rejected: on the nomination aerial it is the neighbouring house south-east of the red boundary, across the driveway. Candidate 1181c91b (661 m2 west) is the 531/533 E. Palace compound west of the boundary. Chosen footprint sits north of the lawn/pavilion inside the boundary, long axis ESE matching the aerial roof, with the guest-apartment footprint (1135454b, 164 m2) behind it to the north-east, not modelled as part of the main house. NRHP point (35.685418,-105.928394) matches the 535 E. Palace Ave. geocode; Palace Ave. curves south-east here, so the point is not erroneous. Identity provisional: scores tie and height is west-slab scale.
Anchor = footprint ring vertex-mean (-105.9283043, 35.68569481666667), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted masses in footprint frame (u at -34.7°, envelope 23.0×15.5 m, centre offset (1.56,-2.57)).
2. Openings/features: doors/windows per Section 7/photos as specified in sculpt.py.
3. Refinement: portals/bands/chimneys/towers/steps as documented; lettering not modelled.

Heights eave 7.5 m / total 8.0 m: West slab 3.6 m; east bedroom block 7.5 m parapet over basement garage level, from elevations/photos. Overture height 3.98 m is west-slab scale only.
Gaps/inference: Guest apartment (second contributing building), garden pavilion, masonry wall and ironwork object not modelled; footprint is main house only. Split-level basement exposure on east approximated from photos/elevations; dentil cornice rendered as brick band.

## Stage 5 fix (judge round)

Candidate is now `rounds/stage-5.gltf` (= `candidate.gltf`), addressing the
independent judge's largest discrepancy. Brick dentil rows and coping lines on both slabs, French-door lintels, half-timber pattern (stiles + mid rail) over east garage door; pale flat roofs. Guest apartment remains omitted: separate footprint outside FOOTPRINTS, cannot add without changing match.
Materials: `write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5)`,
so every material carries an explicit `baseColorFactor` (wall no longer
texture-only). FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting
independent re-judge; no scores claimed here.

## Stage 6 fix (judge round)

Candidate is now `rounds/stage-6.gltf` (= `candidate.gltf`), addressing the
stage-5 judge's largest discrepancy: brick coping moved to accent (roof pale), exposed basement band, split-level junction pier, red-sandstone stair + iron rail, French-door mullions, taller chimney; guest apartment is a separate footprint not in FOOTPRINTS and remains omitted.
Materials: `stage=6` with explicit `baseColorFactor` written for every
material (wall/roof/trim/accent = WALL/ROOF/TRIM/ACCENT in `sculpt.py`).
FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting independent
re-judge; no scores claimed here.

## Judge reviews

# Independent judge — 100003031 Pond-Kelly House (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`100003031-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 3.5/3/3/3/3 = 3.10
Verdict: HELD
Largest discrepancy: Guest apartment (second contributing building) is a separate footprint and not modelled
footprintProblem: split

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Split-level west slab / east vertical slab, tall chimney, stairs and terrace read well; neighbour rejection by nomination aerial is reasoned. Brick dentil cornice/coping, half-timber garage door and French-door rhythm are token, and the guest apartment is omitted.

## Re-judge (stage 5)
Candidate == stage-5; render vs contact/Text photos. Brick dentil/coping, French-door lintels and half-timber garage pattern added (az305); split-level slabs clear. Guest apartment (second contributing building) still omitted as separate footprint.
Re-judge scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Guest apartment omitted; split contributing-building footprint
footprintProblem: split

## Re-judge (stage 6)
Candidate == stage-6; render vs contact/Text photos. Pale roof with brick coping accent, exposed basement band, split-level pier, sandstone stair/rail, French-door mullions and taller chimney read; guest apartment still omitted and openings sparse.
Re-judge scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Guest apartment omitted; split contributing-building footprint
footprintProblem: split
