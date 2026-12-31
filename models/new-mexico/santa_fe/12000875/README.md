---
nrhp_ref: '12000875'
name: Baumann, Jane and Gustave, House and Studio
state: new-mexico
county: santa_fe
city: Santa Fe
address: 409 Camino de Las Animas
gers_id: dcb06098-659c-4524-b586-9819487ee433
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.93704577826087
lat: 35.679514652173914
eave_height_m: 3.8
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000875.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000875.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000875
sculpt: sculpt.py
anchor:
  lon: -105.93704577826087
  lat: 35.679514652173914
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000180000002117e64efa7b5ac075779d0df9d641403959b44afa7b5ac0ce041e73f9d6414086f99749f97b5ac009939856f9d64140ced60b4ff97b5ac0815369d5f8d64140528d4de1f77b5ac0996725adf8d641400ab0d9dbf77b5ac075a5af31f9d64140abc14538f77b5ac0aa2e3b1ff9d64140f39eb93df77b5ac028f4fa93f8d64140f3d203d5f57b5ac0d4c78d6cf8d64140e19524cff57b5ac0154152faf8d64140d05845c9f57b5ac081817bf9f8d641401103b8b4f57b5ac06ec89aecfad6414035666daef57b5ac062760591fbd6414034322317f77b5ac04a6249b9fbd64140db2ed91df77b5ac003b68311fbd641407bf5f1d0f77b5ac062ecce24fbd64140ab798ec8f77b5ac0448b6ce7fbd6414027c34c36f97b5ac02c77b00ffcd64140f83eb03ef97b5ac08b998e4afbd6414086240e34fa7b5ac0268c6665fbd64140e52c4723fa7b5ac00d4460f6fcd64140e348b1edfe7b5ac0a8c06e7dfdd641402a543717ff7b5ac07a34d593f9d641402117e64efa7b5ac075779d0df9d64140
  bbox:
  - -105.9374445
  - 35.6794563
  - -105.9368702
  - 35.6796109
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12000875 — Baumann, Jane and Gustave, House and Studio

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

One-story adobe house, irregular grouping of volumes at different heights, earth stucco, red-brick coping on parapets, entry projects forward/higher than flanking masses, pairs of 4/4 wood double-hung windows flanking roughly centered porch/front door, flat asphalt roofs with canales, enclosed west porch and east screened porch shed roofs, gable-roofed east addition, wood lintels/bull-nosed jambs; studio and shed north of house (separate footprint, not modelled). Text-embedded photos viewed (interiors, studio exterior); Photos PDF not digitized.

Nomination availability: Text digitized and read (Section 7, photos embedded and viewed); Photos PDF not digitized (placeholder). Mapillary not used.

## Match decision

Chosen GERS `dcb06098-659c-4524-b586-9819487ee433` v1, score 40.0, dist 0.0 m,
area 592 m², sources OpenStreetMap.
Chosen top GERS dcb06098, score 40.0, dist 0.0, but 592m2/52m trace is a merged row along Camino de Las Animas; NRHP point at west end identifies Baumann segment - modelled western ~19m segment only, neighbours in trace excluded. Studio candidate 9780c2d6 (108m2, 9.4m north) noted, not modelled. Anchor is merged-trace vertex-mean, unverified for house segment.
Anchor = footprint ring vertex-mean (-105.93704577826087, 35.679514652173914), never the NRHP point
(-105.93744103999995, 35.67953680900007).

## Model / stages / palette / heights

1. Massing: Three varied-height volumes, gabled east addition. Envelope 18.7×5.3 m at 173° in footprint frame, centre offset (4.2,-0.4) from anchor.
2. Openings/features: Paired 4/4 windows, centered porch door.
3. Refinement: Brick coping band, porch posts, chimney.

Heights eave 3.8 m / total 4.3 m: One-story varied volumes from Section 7; no Overture height on chosen trace.
Gaps/inference: House segment width within merged trace approximate; studio/shed omitted; carved wood details not modelled.

## Stage 5 fix (judge round)

Candidate is now `rounds/stage-5.gltf` (= `candidate.gltf`), addressing the
independent judge's largest discrepancy. Paired 4/4 windows resized/recoloured as wood (no oversized red X panels), porch posts/beam at scale, canales, lintels, red-brick coping bands at scale, east gable addition demoted with eave line. Studio/shed remain omitted (separate footprint); merged-row anchor unchanged.
Materials: `write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5)`,
so every material carries an explicit `baseColorFactor` (wall no longer
texture-only). FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting
independent re-judge; no scores claimed here.

## Stage 6 fix (judge round)

Candidate is now `rounds/stage-6.gltf` (= `candidate.gltf`), addressing the
stage-5 judge's largest discrepancy: side windows wood trim not red, east gable demoted, volume junction piers, enclosed west + screened east porch shed roofs, 4/4 mullions; studio/shed separate footprint remains omitted, segment width approximate.
Materials: `stage=6` with explicit `baseColorFactor` written for every
material (wall/roof/trim/accent = WALL/ROOF/TRIM/ACCENT in `sculpt.py`).
FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting independent
re-judge; no scores claimed here.

## Judge reviews

# Independent judge — 12000875 Baumann, Jane and Gustave, House and Studio (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`12000875-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 3.5/3/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Merged 592 m2 row footprint; only western house segment modelled and studio omitted
footprintProblem: merged

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Irregular volumes at varied heights, projecting entry, porch and red-brick coping accent read better than most in this tranche. But the trace is a merged row along Camino de Las Animas, anchor is the merged-trace mean, studio/shed are separate and unmodelled, and paired 4/4 windows are oversized red X panels.

## Re-judge (stage 5)
Candidate == stage-5; render vs contact/Text photos. Wood paired windows, porch at scale, canales/lintels and brick coping added; east gable demoted. Merged row footprint, only western house segment modelled, studio/shed omitted; side windows still red.
Re-judge scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Merged row footprint; studio omitted and segment width approximate
footprintProblem: merged

## Re-judge (stage 6)
Candidate == stage-6; render vs contact/Text photos. Wood side windows, demoted east gable, junction piers, enclosed/screened porch roofs and mullions added, but red porch accent overstates, az125 face blank, studio/shed omitted and segment width approximate.
Re-judge scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Merged row footprint; studio omitted and segment width approximate
footprintProblem: merged
