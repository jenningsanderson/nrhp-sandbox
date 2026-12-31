---
nrhp_ref: '79000764'
name: Hopffgarten House
state: idaho
county: ada
city: Boise
address: 1115 W. Boise Ave.
gers_id: ffe80014-313c-4978-b001-58b686824856
overture_version: 2
status: finished
held_reason: null
lon: -116.19552135
lat: 43.59138635
eave_height_m: 7.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000764.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000764.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000764
sculpt: sculpt.py
anchor:
  lon: -116.19552135
  lat: 43.59138635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000642fca22830c5dc0f6f708ebb5cb4540d9e32abb850c5dc03ab187f6b1cb454057c62bb5830c5dc00c957f2dafcb4540e211cb1c810c5dc0c8db0022b3cb4540642fca22830c5dc0f6f708ebb5cb4540
  bbox:
  - -116.1956623
  - 43.5912835
  - -116.1953804
  - 43.5914892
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

# 79000764 — Hopffgarten House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical).
Status held: awaiting independent re-judge of stage-5. Judge scores in JUDGE.md are the pre-fix stage-3 scores, untouched.

## Stage-5 fix (2026-12-31, one round, stop for re-judge)

Two-storey Doric portico rebuilt at scale: massive columns (r 0.47) with capitals and bases, wider pediment in wall material with entablature and eyelid window; the bay window it frames is now modelled (hexagonal bay with windows on three faces, both storeys); porch roof given a deep fascia, porch columns thickened with capitals, deck in wall material; flared eaves modelled as a projecting eave slab under a wider hip overhang; north side and rear fenestrated in the facade rhythm.
Status remains HELD pending independent re-judge; JUDGE.md scores untouched. Candidate = `rounds/stage-5.gltf` (byte-identical). FOOTPRINTS/anchor unchanged; wall baseColorFactor white/absent with texture carrying colour, trim cream [0.88,0.83,0.72], accent [0.10,0.14,0.18].

## Evidence (Section 7 read; Photos PDF viewed)

Large two-and-one-half story frame Georgian Revival house, symmetrical facade spanned by one-story porch, two-story central pedimented portico with Doric columns framing bay window, tiled hipped roof with wide flared eaves, eyelid window in pediment. Photo front from northeast.

## Match decision

Candidate 0 dist 3.6 m, 18.5x13.7 m, area 253 m2 at 1115 W Boise Ave (present Rae Chiropractic Center name). Rejected neighbouring houses 22+ m away.
Anchor = footprint ring vertex-mean (-116.19552135, 43.59138635), never the NRHP point
(-116.19537137699996, 43.591364303000034). County verified Ada in matches record.
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 46.3 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 7.2 m / total 11.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.84, 0.76, 1], roof [0.48, 0.34, 0.26, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Enclosed side porch/rear rooms simplified; fish ponds/hedge/pillars not modelled.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 79000764 Hopffgarten House (stage-3)
Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Two-storey Doric portico is thin-posted and token; bay window behind it missing
footprintProblem: none

Large 2.5-storey frame house, symmetrical facade, one-storey porch spanning the front, central pedimented portico with eyelid window, hipped tiled roof with flared eaves and chimney, matching nomination/photo in massing; footprint 18.5x13.7 m at address, height 11.0 m. Portico columns are thin sticks rather than massive Doric columns, pediment is small, the bay window it frames is absent, porch roof is a thin slab, and side/rear walls are largely blank clapboard with tall black windows. Wall texture cream, roof brown tile. 3,714 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.

## Re-judge (stage-5)

Scores: 4/3/4/3/4 = 3.6
Verdict: PASS
Largest discrepancy: eyelid window is a black oval and flared eaves/windows remain simplified plain black rectangles
footprintProblem: none

Two-storey Doric portico now reads at scale with massive columns, capitals/bases, pediment and the hexagonal bay window behind it on both storeys; one-storey porch, hipped tiled roof, chimney and fenestrated side/rear match the NPS photo/text. Mean 3.6, no category below 3, footprint fit 4, no cap: PASS. Candidate byte-identical to stage-5; 5,008 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature spires/cornices/porches) checked against cached NPS Text/Photos in cache-tranche2-29, README stage-5 fix claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-5.gltf for all 19. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.
