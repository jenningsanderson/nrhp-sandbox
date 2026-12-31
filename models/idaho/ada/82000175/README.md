---
nrhp_ref: '82000175'
name: Abbs, Walter, House
state: idaho
county: ada
city: Boise
address: 915 Fort St.
gers_id: baa961e3-bc57-40bb-ab10-6aab55681684
overture_version: 2
status: finished
held_reason: null
lon: -116.19950815
lat: 43.622399575
eave_height_m: 3.6
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000175.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000175.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000175
sculpt: sculpt.py
anchor:
  lon: -116.19950815
  lat: 43.622399575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000083f178ffc40c5dc07b21d390a7cf4540a26f1cc2c20c5dc02b44d14daccf4540fbb1497ec40c5dc0a7e9b303aecf4540f47574b7c60c5dc06207df45a9cf454083f178ffc40c5dc07b21d390a7cf4540
  bbox:
  - -116.1996287
  - 43.6223012
  - -116.1993871
  - 43.622498
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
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

# 82000175 — Abbs, Walter, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical).
Status held: awaiting independent re-judge of stage-5. Judge scores in JUDGE.md are the pre-fix stage-3 scores, untouched.

## Stage-5 fix (2026-12-31, one round, stop for re-judge)

Wraparound porch rebuilt with a deep fascia, substantial posts with capitals and a wall-material deck; pent eave modelled as a projecting shed slab over the front gable; parlor window given its geometric lights (centre mullion + transom bar proud of the glass); dimple window as a small ringed disc; beveled bay windows on the angled faces; rear ells fenestrated on end and both sides; eave cornice on the forward ell.
Status remains HELD pending independent re-judge; JUDGE.md scores untouched. Candidate = `rounds/stage-5.gltf` (byte-identical). FOOTPRINTS/anchor unchanged; wall baseColorFactor white/absent with texture carrying colour, trim cream [0.88,0.83,0.72], accent [0.10,0.14,0.18].

## Evidence (Section 7 read; Photos PDF viewed)

Modest one-story Queen Anne frame cottage, main block lateral to Fort St, gabled roof over beveled bay at left, large gabled ell forward right of center, hip-roofed wraparound porch on plain posts, rear gabled and hipped ells, shiplap siding, front gable pent eave and dimple window. Photo from northeast.

## Match decision

Candidate 0 point-in, 19.4x10.3 m, area 199 m2 at 915 Fort; depth includes front ell/porch and rear ells, width is Fort St frontage. Rejected neighbouring houses candidates 1-2.
Anchor = footprint ring vertex-mean (-116.19950815, 43.622399575), never the NRHP point
(-116.19941912899998, 43.622457016000055). County verified Ada in matches record.
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 55.4 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.6 m / total 6.5 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.86, 0.82, 0.74, 1], roof [0.42, 0.39, 0.36, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Beveled bay approximated hexagonal; second entrance conversion simplified; geometric lights shown plain.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000175 Abbs, Walter, House (stage-3)
Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Wraparound porch and pent eave are token thin slabs; rear ells blank
footprintProblem: none

One-storey Queen Anne cottage lateral to Fort St with beveled-bay gable, large forward gabled ell right of centre, dimple window in the front gable, large parlor window, hip-roofed wraparound porch on plain posts and rear gabled/hipped ells, matching nomination/photo in massing; point-in footprint 19.4x10.3 m, height 6.5 m, shiplap texture cream. Porch roof/posts and pent eave are thin token elements, parlor window is a solid black square without geometric lights, side windows are slits and rear ell walls blank. 2,198 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.

## Re-judge (stage-5)

Scores: 4/3/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: wraparound porch roof remains thin, dimple window is a black disc not the documented rectangle, and windows are plain black rectangles
footprintProblem: none

Lateral Queen Anne cottage, beveled bay, forward gabled ell, pent eave, divided parlor window, substantial porch posts with capitals and fenestrated rear ells match NPS text/photo in massing. Mean remains below the 3.5 PASS threshold. Candidate byte-identical to stage-5; 2,808 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature spires/cornices/porches) checked against cached NPS Text/Photos in cache-tranche2-29, README stage-5 fix claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-5.gltf for all 19. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.

## Final re-judge (stage-6)

Final scores: 4/3/4/3/4 = 3.6
Verdict: PASS
Largest discrepancy: windows are plain black rectangles and porch posts are chunky cream blocks against the shiplap
footprintProblem: none

Lateral one-storey Queen Anne cottage with beveled-bay gable, forward gabled ell, hip-roofed wraparound porch on substantial posts, pent eave with brackets, laterally disposed rectangular dimple window, divided parlor window and fenestrated rear ells match NPS text/photo. 3,020 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature parapet/arcade/fleche/porch/turrets/cornice) checked against cached NPS Text/Photos in cache-tranche2-29, README evidence/match claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-6.gltf. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.
