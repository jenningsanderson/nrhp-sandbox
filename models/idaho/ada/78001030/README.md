---
nrhp_ref: '78001030'
name: Boise City National Bank
state: idaho
county: ada
city: Boise
address: 8th and Idaho Sts.
gers_id: 214a4d4c-72a5-4d83-baac-d4459a3b5106
overture_version: 1
status: finished
held_reason: null
lon: -116.20328730833334
lat: 43.61634356666667
eave_height_m: 15.0
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001030.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001030.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001030
sculpt: sculpt.py
anchor:
  lon: -116.20328730833334
  lat: 43.61634356666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000724eeca1fd0c5dc043650d28e5ce4540bc8b9c2a040d5dc0879dcebaebce454026f103a1060d5dc0a86cfd99e6ce454015d16520050d5dc00eae6f16e5ce4540f2118cde040d5dc0676902a0e5ce4540e6f6dc53030d5dc0d3af6312e4ce4540b13f3f42030d5dc0689d4c37e4ce4540a6c5cf35020d5dc0c763062ae3ce4540c99bb289020d5dc0daba8a7be2ce4540dc51f75c010d5dc0f891b64ce1ce45408efc6607010d5dc0cef863ffe1ce45408f5ec3c2ff0c5dc0101c3cb8e0ce4540724eeca1fd0c5dc043650d28e5ce4540
  bbox:
  - -116.2035296
  - 43.6162329
  - -116.2029805
  - 43.6165689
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

# 78001030 — Boise City National Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical).
Status held: awaiting independent re-judge of stage-5. Judge scores in JUDGE.md are the pre-fix stage-3 scores, untouched.

## Stage-5 fix (2026-12-31, one round, stop for re-judge)

Elliptical portal enlarged (3.4 m segmental arch, flanking columns at documented scale, steps); blind arcade row added under a projecting cornice on both street faces with larger crenellation blocks; paired round-arched windows widened to 1.3 m; rear and west walls fenestrated in the bay rhythm so string courses no longer stripe blank walls; parapet taller with roof slab lowered/inset.
Status remains HELD pending independent re-judge; JUDGE.md scores untouched. Candidate = `rounds/stage-5.gltf` (byte-identical). FOOTPRINTS/anchor unchanged; wall baseColorFactor white/absent with texture carrying colour, trim cream [0.88,0.83,0.72], accent [0.10,0.14,0.18].

## Evidence (Section 7 read; Photos PDF viewed)

Four-story rusticated sandstone Richardsonian Romanesque bank; Eighth St facade three bays with central elliptical-arch portal; Idaho St side seven bays with round-arched openings; paired round-arched third-story windows; crenellated parapet over blind arcade. Photo front/side.

## Match decision

Candidate 0 named Boise City National Bank, point-in, area 765 m2, notched Idaho St arcade outline. Rejected Eighth & Main tower and Mode Building candidates.
Anchor = footprint ring vertex-mean (-116.20328730833334, 43.61634356666667), never the NRHP point
(-116.20309346199997, 43.616404884000076). County verified Ada in matches record.
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -34.6 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 15.0 m / total 16.2 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.62, 0.52, 0.42, 1], roof [0.36, 0.34, 0.32, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Arcade recesses simplified to protruding bays; modern aluminium frames shown as plain dark sash.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 78001030 Boise City National Bank (stage-3)
Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Crenellated parapet/blind arcade and elliptical portal are token; rear wall blank
footprintProblem: none

Four-storey rusticated sandstone block, three-bay Eighth St front with central arched portal, seven-bay Idaho St side with round-arched openings and paired upper windows, matching nomination/photo in rhythm. Windows render as narrow pointed slits rather than round-arched sash, portal is small and flat, crenellation is a row of tiny blocks with no blind arcade, and cream string courses stripe otherwise blank rear/side walls (half the +X projection is blank). Stone texture colour plausible (mean 0.61,0.51,0.42). Named point-in footprint 765 m2, height 16.2 m, 9,992 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.

## Re-judge (stage-5)

Scores: 4/3/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: blind arcade and crenellation remain token teeth clipped at the parapet, and upper windows are pointed slits, not round-arched sash
footprintProblem: none

Four-storey rusticated sandstone block, three-bay front with enlarged elliptical portal and columns, seven-bay side and fenestrated rear/west walls match NPS rhythm. Ornament does not read at scale. Candidate byte-identical to stage-5; 15,382 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature spires/cornices/porches) checked against cached NPS Text/Photos in cache-tranche2-29, README stage-5 fix claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-5.gltf for all 19. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.

## Final re-judge (stage-6)

Final scores: 4/3/4/3/4 = 3.6
Verdict: PASS
Largest discrepancy: elliptical portal is a blank grey infill and upper windows are pointed rather than round-arched sash
footprintProblem: none

Four-storey rusticated sandstone block, three-bay Eighth St front with enlarged elliptical portal and columns, seven-bay Idaho St side, paired upper windows and fenestrated rear/west walls; dense blind arcade and crenellated merlons now read at the parapet in elevation and iso. 18,636 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature parapet/arcade/fleche/porch/turrets/cornice) checked against cached NPS Text/Photos in cache-tranche2-29, README evidence/match claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-6.gltf. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.
