---
nrhp_ref: '76000664'
name: Immanuel Evangelical Lutheran Church
state: idaho
county: ada
city: Boise
address: 707 W. Fort St.
gers_id: c9423f09-cbd5-4aa4-b805-d3e21db082de
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.20235733636365
lat: 43.621353733333336
eave_height_m: 6.0
total_height_m: 15.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000664.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000664.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000664
sculpt: sculpt.py
anchor:
  lon: -116.20235733636365
  lat: 43.621353733333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000022000000a91cee7ef00c5dc0291ab50c82cf454054feb5bcf20c5dc001adaf647dcf4540089bf001f00c5dc00f4d34a37acf454027309dd6ed0c5dc0e38dcc237fcf454010087426ed0c5dc0a2e6f5717ecf4540faebba5ce90c5dc0b538be5186cf4540e7ab3f1dea0c5dc00218851387cf4540d6fb32bde90c5dc061342bdb87cf4540d4939e8eec0c5dc0720976b28acf4540b5caa722f00c5dc087c0914083cf454037610cf6f00c5dc033d6a31584cf45402cb98ac5ef0c5dc026dafa8e86cf454026c808a8f00c5dc04a68267387cf4540ab7015d5ec0c5dc0e66fe7678fcf4540bb42c472f00c5dc0679eb70c93cf45409bd5f14ef40c5dc0d7a0d4038bcf4540ca2544aff50c5dc0c42fab668ccf4540e1d7a3cbf60c5dc04ed76e168acf4540cf801f7af70c5dc066ff97c68acf45400675dbcff30c5dc020f2f16492cf4540f32b8ce3f60c5dc0b4a5587f95cf4540bdfe243ef70c5dc0e4439ac294cf4540f25602cef70c5dc00d7b905495cf45402c91555bfb0c5dc058e949f48dcf45400ea6bcb1fb0c5dc082829c418dcf454074e492f4fa0c5dc0f4e159828ccf4540fc1d8a02fd0c5dc0fc82273e88cf4540a4c7ef6dfa0c5dc033d06ba285cf4540fe18294af80c5dc09098ea138acf4540949cb8c1f50c5dc07f1fc48487cf45407bf25597f80c5dc0530f2ca281cf45408808a469f50c5dc02569ed6c7ecf4540254c07a1f20c5dc022c7d63384cf4540a91cee7ef00c5dc0291ab50c82cf4540
  bbox:
  - -116.2029425
  - 43.6209301
  - -116.2017433
  - 43.6217498
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000664 — Immanuel Evangelical Lutheran Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical).
Status held: awaiting independent re-judge of stage-5. Judge scores in JUDGE.md are the pre-fix stage-3 scores, untouched.

## Stage-5 fix (2026-12-31, one round, stop for re-judge)

Merged-complex slab removed: plinth tightened to a 0.15 m slab around the documented 38x64 ft church only, inside the outline and never overshooting it; the 3,803 m2 outline remainder is not modelled as a dark roof-material slab (too-big/footprint-fit cap stands honestly). Spire rebuilt tall and narrow (panelized frustum to 14.85 m + cross) with gabled dormer ventilators on four faces, corner pinnacles, tower buttresses and cornice; nave/transept pitches steepened; stone first floor now light stone tone with coursing lines under the shingled upper walls, not a solid dark-brown band.
Status remains HELD pending independent re-judge; JUDGE.md scores untouched. Candidate = `rounds/stage-5.gltf` (byte-identical). FOOTPRINTS/anchor unchanged; wall baseColorFactor white/absent with texture carrying colour, trim cream [0.88,0.83,0.72], accent [0.10,0.14,0.18].

## Evidence (Section 7 read; Photos PDF viewed)

Sandstone/shingle Gothic church, "measuring only 38 x 64'", cruciform, shallow transepts, tower on northeast corner with spire, Gothic portal/window, stone first floor and shingled second. Photo looking west: tower, spire, transept.

## Match decision

Candidate 0 is a 3,803 m2 merged church complex outline, dist 5.3 m; documented 11.6x19.5 m church inset at NRHP point on demoted plinth remainder. Rejected candidate 1 (4,702 m2 merged block) and far Capitol/state buildings.
Anchor = footprint ring vertex-mean (-116.20235733636365, 43.621353733333336), never the NRHP point
(-116.20228747799996, 43.621126435000065). County verified Ada in matches record.
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 55.0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 6.0 m / total 15.3 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.84, 0.76, 1], roof [0.34, 0.3, 0.26, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Merged outline does not isolate historic church; inset position from NRHP point/address, tower corner from photo; newer 1960 structure not modelled beyond plinth.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 76000664 Immanuel Evangelical Lutheran Church (stage-3)
Scores: 3/3/2/2/1 = 2.20
Verdict: HELD
Largest discrepancy: Dark plinth slab of the 3,803 m2 merged complex dominates the 38x64 ft church (~17x) in every view
footprintProblem: too-big

Zoom renders excluding the plinth show cruciform church, shallow transepts, NE tower, Gothic portal/window and crosses, broadly as documented. But in the candidate as shipped the historic church is a small inset on a vast dark roof-material slab covering the whole merged outline (98.5x92.3 m diagonal), far beyond a low quiet plinth — footprint fit capped. Church itself: spire is a squat pyramid without gabled dormer ventilators/finial detail, stone first floor renders as a solid dark-brown band under cream clapboard (two-tone split wrong in value), windows plain black arches. Height 15.3 m, 10,682 tris (6,294 plinth).

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.

## Re-judge (stage-5)

Scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: merged-complex outline is far larger than the documented 38x64 ft church, so the too-big cap stands even though the plinth is now tight
footprintProblem: too-big

The dark merged slab is gone: a 0.15 m plinth sits tight around the cruciform church, spire is taller with dormer ventilators, pinnacles and buttresses, and pitches are steeper. Spire remains broad against the slender NPS spire and the stone first floor reads as siding bands, not stone. Candidate byte-identical to stage-5; 6,514 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature spires/cornices/porches) checked against cached NPS Text/Photos in cache-tranche2-29, README stage-5 fix claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-5.gltf for all 19. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.
