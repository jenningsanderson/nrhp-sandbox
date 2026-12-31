---
nrhp_ref: 07000948
name: Smyth Public Library
state: new-hampshire
county: rockingham
city: Candia
address: 194 High St.
gers_id: 8f17a5ca-3078-4d03-8c46-1d6d0b0c6fe2
overture_version: 2
status: finished
lon: -71.302315
lat: 43.0633009625
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000948.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000948.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000948
sculpt: sculpt.py
anchor:
  lon: -71.302315
  lat: 43.0633009625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006855f08057d351c0d4f02dac1b8845400dbcff345ad351c074ce4f711c8845409cbb02765ad351c0d5809c8b1a88454055e12aaa59d351c0b7ddba511a8845401465cae259d351c0b2b0f1aa18884540b50309e558d351c0b254cd621888454002a150aa58d351c02efaaf181a8845400376dabf57d351c040db6ad6198845406855f08057d351c0d4f02dac1b884540
  bbox:
  - -71.3023963
  - 43.0632442
  - -71.3022158
  - 43.063368
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000948 — Smyth Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

1932 Smyth Public Library: main block parallel High St 1-story gable brick Flemish bond on high grooved-concrete basement (exposed south), center north small 1-story gable wooden entrance pavilion rusticated boards Doric pilasters triglyphs 8-panel door curved transom date/title gable granite steps, center rear south gable wing 2 levels brick over concrete, all slate roofs copper ridges/gutters box cornices modillions north, main windows 6/9 curved upper sash segmental brick arches limestone keystones (north 4 side bays, gable ends 2 each, south 4), rear wing 6/6 shorter, chimneys both main ridge ends (west false). Photo viewed.

## Match decision

Identity: confident. Top 8f17a5ca score47.2 dist7.9m area115.4 name 'Frederick Smyth Library' - confident; footprint = main+rear wing, pavilion protrudes beyond outline. Others >148m rejected.
Chosen GERS `8f17a5ca-3078-4d03-8c46-1d6d0b0c6fe2` v2, score 47.2, dist 7.9 m,
area 115.4 m². Anchor = footprint ring vertex-mean
(-71.302315, 43.0633009625), never the NRHP point (-71.30225893199997, 43.06317938700005).

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof forms per nomination (frame u at -11°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tower/belfry/dormers as documented.

Eave 5.6/ridge 8.6m main block from 1-story+basement form/photo; pavilion beyond footprint outline flagged. Unseen elevations follow documented rhythm. Mapillary not used.

## Stage 5 fix

5. Dark Flemish-bond brick (wall colour deepened, brick texture kept), entrance pavilion rebuilt white (trim) with Doric pilasters, frieze with triglyph slots and date/title panel in the gable (lettering not modelled); basement grooved concrete (trim bands with dark groove lines, both blocks); windows dark glass instead of near-white accent. Pavilion still protrudes beyond footprint outline, as flagged.

## Judge reviews

# Judge review — 07000948 Smyth Public Library
Judge agent: 30ed97ee-0195-41e3-abd5-bd66e1e0d86e (separate judge)
Final scores: 4/4/3/2/4 = 3.40
Verdict: HELD
Largest discrepancy: Brick renders pale beige and the entrance pavilion/basement are near-white; restore dark Flemish-bond brick, white rusticated pavilion and grooved-concrete basement.
footprintProblem: none
Massing is right: 1-story gabled main block parallel to High St, center rear gable wing and small center entrance pavilion, chimneys at both ridge ends.
Window rhythm matches: 4 arched bays north and south, 2 per gable end, shorter rear-wing windows.
Materials fail the photo: the dark brick building reads as beige stucco, the white wooden pavilion is indistinguishable from the walls, and no Doric pilasters/triglyphs/date panel are shown.
Pavilion protrudes beyond the footprint outline, as flagged, which is acceptable for identity but noted.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Entrance pavilion still protrudes beyond the footprint outline and its date/title panel is blank; lettering and triglyph detail remain schematic.
footprintProblem: none
Materials fixed: dark Flemish-bond brick texture (mean ~92,44,30 vs 133,72,59), white pavilion with Doric pilasters/frieze/date panel, grooved-concrete basement bands, dark glass.
Massing and 4-bay arched rhythm unchanged from stage 3, chimneys at both ridge ends; basement groove stripes are slightly over-regular but documented.
Clear improvement vs prior 3.40, no regression.
