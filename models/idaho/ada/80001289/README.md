---
nrhp_ref: '80001289'
name: Short, O. F., House
state: idaho
county: ada
city: Eagle
address: W of Eagle on ID 44
gers_id: c0bcc7a9-6b68-41ce-9d28-6ee29233b88d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.36210233333334
lat: 43.70162766666667
eave_height_m: 4.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001289.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001289.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001289
sculpt: sculpt.py
anchor:
  lon: -116.36210233333334
  lat: 43.70162766666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000049a297512c175dc0e4da5031ced94540c6dd205a2b175dc0145fed28ced94540de1fef552b175dc04147ab5ad2d94540a75ce15d2e175dc0e23e726bd2d9454077d844662e175dc0df516342ccd945403160c9552c175dc00fd6ff39ccd9454049a297512c175dc0e4da5031ced94540
  bbox:
  - -116.362207
  - 43.701545
  - -116.36202
  - 43.701734
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001289 — Short, O. F., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical).
Status held: awaiting independent re-judge of stage-5. Judge scores in JUDGE.md are the pre-fix stage-3 scores, untouched.

## Stage-5 fix (2026-12-31, one round, stop for re-judge)

East porch rebuilt open: battered stepped piers in wall material, separated porch lights instead of a blank cream box with one huge black window, wood upper sun porch as columns + glazing band + crenellated parapet in wall material; dormers enlarged with paired sash (centre mullions); single small chimney as photographed (oversized pair removed); eave cornice; east/rear walls fenestrated; plinth tightened to 0.18 m. Wall texture remains coursed stone — no cobblestone texture exists in the material set, so cobble relief is not claimed. Woodshed/garage still omitted — one-of-several stands.
Status remains HELD pending independent re-judge; JUDGE.md scores untouched. Candidate = `rounds/stage-5.gltf` (byte-identical). FOOTPRINTS/anchor unchanged; wall baseColorFactor white/absent with texture carrying colour, trim cream [0.88,0.83,0.72], accent [0.10,0.14,0.18].

## Evidence (Section 7 read; Photos PDF viewed)

One-and-one-half story cobblestone classical box, hipped roof with four hipped dormers over paired sash, left-of-center entry, elaborate ell-shaped east porch with battered piers, wood upper sun porch and crenellated parapet; cobblestone woodshed/garage behind. Photo from south.

## Match decision

Candidate 0 dist 9.0 m, area 278 m2 L-outline north of Hwy 44; house box+porch inset on demoted plinth. Rejected candidate 1 similar L-outline 24.6 m north as neighbouring house. Woodshed/garage are additional contributing buildings not isolated in footprint.
Anchor = footprint ring vertex-mean (-116.36210233333334, 43.70162766666667), never the NRHP point
(-116.36218905799996, 43.70181567900005). County verified Ada in matches record.
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 89.6 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 4.6 m / total 8.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.58, 0.52, 0.46, 1], roof [0.55, 0.53, 0.5, 1],
accent [0.10, 0.14, 0.18, 1], texture stone; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Outbuildings omitted; cobble texture generic stone; porch upper level simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 80001289 Short, O. F., House (stage-3)
Scores: 3/2/2/2/3 = 2.40
Verdict: HELD
Largest discrepancy: East porch is a blank cream/white trim box with a huge black window; cobblestone renders as ashlar block
footprintProblem: one-of-several

One-and-a-half-storey hipped-roof box with dormers, left-of-centre entry and east porch massing is present, height 8.0 m, inset on grey plinth in the 278 m2 L-outline. But dormers are single square lights instead of paired sash, two oversized grey-capped chimneys are invented (photo shows one small chimney), the elaborate ell porch with battered piers/upper sun porch/crenellated parapet renders as a blank white volume plus an oversized black rectangle, and wall texture is regular ashlar, not cobblestone. Woodshed/garage omitted: one-of-several, not a cap. 2,446 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.

## Re-judge (stage-5)

Scores: 3/3/3/2/3 = 2.8
Verdict: HELD
Largest discrepancy: cobblestone still renders as regular ashlar block and windows are oversized black rectangles; woodshed/garage omitted
footprintProblem: one-of-several

Hipped-roof stone house, paired-sash dormers, open east porch with battered piers, glazing band, upper sun porch and crenellated parapet are present, single small chimney. Material relief is not cobble, as README honestly states. One-of-several is not a cap; mean is below PASS. Candidate byte-identical to stage-5; 3,266 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature spires/cornices/porches) checked against cached NPS Text/Photos in cache-tranche2-29, README stage-5 fix claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-5.gltf for all 19. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.
