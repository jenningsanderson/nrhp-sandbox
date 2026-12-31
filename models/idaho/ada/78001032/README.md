---
nrhp_ref: '78001032'
name: Elks Temple
state: idaho
county: ada
city: Boise
address: 310 Jefferson St.
gers_id: 6139987c-80d8-48c6-a4ff-72a234bb9c06
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.2024244
lat: 43.618163425
eave_height_m: 15.5
total_height_m: 16.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001032.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001032.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001032
sculpt: sculpt.py
anchor:
  lon: -116.2024244
  lat: 43.618163425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f8f99408f90c5dc09714c4e51dcf4540b317c04af40c5dc041f50f2219cf4540619e3afbef0c5dc0e9482eff21cf4540893952c7f40c5dc0ec9799e326cf4540f8f99408f90c5dc09714c4e51dcf4540
  bbox:
  - -116.2026998
  - 43.6179545
  - -116.2021473
  - 43.6183743
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001032 — Elks Temple

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical).
Status held: awaiting independent re-judge of stage-5. Judge scores in JUDGE.md are the pre-fix stage-3 scores, untouched.

## Stage-5 fix (2026-12-31, one round, stop for re-judge)

Large bracketed cornice built at scale (0.62 m projecting slab with dentil/bracket rows on all four sides) and a real balustraded parapet (rails + balusters all round) replacing token teeth; paired sash widened to 1.35 m; the two blank elevations fenestrated in the same bay rhythm so the iso is no longer a striped blank box; roof slab lowered/inset behind the parapet. Total height revised to 16.7 m for cornice + balustrade over the 15.5 m eave.
Status remains HELD pending independent re-judge; JUDGE.md scores untouched. Candidate = `rounds/stage-5.gltf` (byte-identical). FOOTPRINTS/anchor unchanged; wall baseColorFactor white/absent with texture carrying colour, trim cream [0.88,0.83,0.72], accent [0.10,0.14,0.18].

## Evidence (Section 7 read; Photos PDF viewed)

Four-story brick modified Italian palazzo Elks Temple, five bays wide, Boise sandstone trim, large bracketed cornice and balustraded parapet; Ninth St side follows Jefferson facade; double-hung sash with sandstone sills. Photo front/side from northwest.

## Match decision

Candidate 0 point-in at 310 Jefferson, 36.9x28.8 m, area 1,050 m2 (present name One Jefferson Place). Rejected brewpub and smaller neighbouring blocks 31+ m away.
Anchor = footprint ring vertex-mean (-116.2024244, 43.618163425), never the NRHP point
(-116.20232613899998, 43.61820036200004). County verified Ada in matches record.
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 55.4 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 15.5 m / total 16.7 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.5, 0.28, 0.2, 1], roof [0.36, 0.34, 0.32, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Elk head/signage omitted; bricked-in left bay shown as plain sash rhythm; first-story veneer simplified as band.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 78001032 Elks Temple (stage-3)
Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Bracketed cornice and balustraded parapet absent; two elevations are blank striped brick
footprintProblem: none

Four-storey brick palazzo, five-bay Jefferson front and Ninth St side with paired sash and black ground-floor openings, height 16.4 m on 36.9x28.8 m point-in footprint. The defining large bracketed cornice and balustraded parapet reduce to tiny bracket teeth under a flat roof slab; sandstone trim is repeated cream stripes; the other two elevations are entirely blank, so iso is dominated by a striped brick box. Brick texture correct. Footprint claim none accepted but depth/blank sides limit fit score. 8,498 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.

## Re-judge (stage-5)

Scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: large bracketed cornice and balustraded parapet still read as a thin cream dentil line under a dark roof slab
footprintProblem: none

Four-storey brick palazzo with paired sash widened and all four elevations fenestrated, so the blank striped box is cured. Zoom QA confirms cornice/balusters do not read at the documented scale. Candidate byte-identical to stage-5; 20,820 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature spires/cornices/porches) checked against cached NPS Text/Photos in cache-tranche2-29, README stage-5 fix claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-5.gltf for all 19. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.
