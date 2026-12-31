---
nrhp_ref: '78001035'
name: St. John's Cathedral
state: idaho
county: ada
city: Boise
address: 8th and Hays Sts.
gers_id: 8f21b3b3-d99f-429e-bf06-4896c6af46fa
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.19861194285714
lat: 43.62146950714286
eave_height_m: 10.0
total_height_m: 21.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001035.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001035.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001035
sculpt: sculpt.py
anchor:
  lon: -116.19861194285714
  lat: 43.62146950714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000005a10cafbb80c5dc0ea060abc93cf45407077d66ebb0c5dc0c3e1bb838ecf4540a1ed3d01b90c5dc02f14b01d8ccf4540488b3386b90c5dc042e1fd028bcf45401f155a31b70c5dc0b446f3b688cf4540c659c7a7b60c5dc09c74b6db89cf4540dad028b8b30c5dc0a9e628f686cf454003da0c26b40c5dc0741b1e0c86cf454015037f53b30c5dc0da42eb3c85cf454046d8a667b00c5dc02a2966738bcf45407a0d0bffb30c5dc010655efd8ecf454039c25895b30c5dc0e0f42ede8fcf4540a355d22fb60c5dc01aed026f92cf4540fcf95ba7b60c5dc0f12bd67091cf45405a10cafbb80c5dc0ea060abc93cf4540
  bbox:
  - -116.19894
  - 43.6212536
  - -116.1982669
  - 43.621696
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001035 — St. John's Cathedral

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical).
Status held: awaiting independent re-judge of stage-5. Judge scores in JUDGE.md are the pre-fix stage-3 scores, untouched.

## Stage-5 fix (2026-12-31, one round, stop for re-judge)

Fleche rebuilt tall at documented scale (octagonal drum with arched openings, steep spire to 20.65 m + cross, within the 21.2 m total); front gable raised and given its statue niche with figure and cross, twin towers given corner pinnacles; rose window reduced to a ringed wheel with hub instead of an oversized solid black disc (no invented spokes); nave/transept roof pitch steepened; nave windows widened; buttresses and eave cornice added.
Status remains HELD pending independent re-judge; JUDGE.md scores untouched. Candidate = `rounds/stage-5.gltf` (byte-identical). FOOTPRINTS/anchor unchanged; wall baseColorFactor white/absent with texture carrying colour, trim cream [0.88,0.83,0.72], accent [0.10,0.14,0.18].

## Evidence (Section 7 read; Photos PDF viewed)

Romanesque rusticated sandstone cathedral, cruciform with fleche and circular apse; "170' from front to rear, 95' through transepts and 65' across nave"; twin abbreviated corner towers, triumphal entry, wheel window, rose windows. Photo: front, nave, fleche.

## Match decision

Candidate 0 named Cathedral of Saint John the Evangelist, point-in, area 1,231 m2; outline extents 50.6 m long / 30.1 m transept converge with documented 51.8 / 29.0 m. Rejected neighbouring merged block and St Michael candidate.
Anchor = footprint ring vertex-mean (-116.19861194285714, 43.62146950714286), never the NRHP point
(-116.19856473399994, 43.621460580000075). County verified Ada in matches record.
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 55.6 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 10.0 m / total 21.2 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.66, 0.58, 0.48, 1], roof [0.34, 0.32, 0.3, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Wheel/rose tracery shown as plain disc (no invented spokes); apse bay windows simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 78001035 St. John's Cathedral (stage-3)
Scores: 3/3/2/4/4 = 3.20
Verdict: HELD
Largest discrepancy: Fleche is a token squat cone and front gable/rose tracery are missing (solid black disc)
footprintProblem: none

Cruciform rusticated sandstone cathedral with transepts, circular apse, twin abbreviated front towers, wheel/rose window and triple entry; extents 50.6 m / 30.1 m converge with documented 170 ft / 95 ft, height 21.1 m, stone texture good (mean 0.65,0.57,0.47). However nave roof pitch is low, front gable with statue is absent (flat tower tops), rose renders as an oversized solid black disc, fleche is a small cone instead of the tall spire in the photo, and nave windows are narrow slits. No invented spokes, correctly. 19,756 tris — largest candidate, panelised.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.

## Re-judge (stage-5)

Scores: 3/3/3/4/4 = 3.4
Verdict: HELD
Largest discrepancy: fleche remains a squat cone, not the tall spire in the NPS photo, and the rose is a black disc with hub, no tracery
footprintProblem: none

Cruciform rusticated sandstone massing, transepts, circular apse, twin towers with pinnacles, triple entry, buttresses and widened nave windows read, extents converging with documented dimensions. Signature fleche/front gable do not. Candidate byte-identical to stage-5; 25,142 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature spires/cornices/porches) checked against cached NPS Text/Photos in cache-tranche2-29, README stage-5 fix claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-5.gltf for all 19. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.

## Final re-judge (stage-6)

Final scores: 3/3/3/4/4 = 3.4
Verdict: HELD
Largest discrepancy: fleche remains a small crocketed cone, not the tall slender spire in the NPS photo, and the front statue is a token post
footprintProblem: none

Cruciform rusticated sandstone massing, transepts, circular apse, twin abbreviated towers with pinnacles, stepped front gable, spoked wheel window, triple entry, buttresses and tall nave windows read, extents converging with documented 170 ft / 95 ft. Signature fleche scale is not recovered. 29,134 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature parapet/arcade/fleche/porch/turrets/cornice) checked against cached NPS Text/Photos in cache-tranche2-29, README evidence/match claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-6.gltf. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.
