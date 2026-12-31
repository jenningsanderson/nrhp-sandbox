---
nrhp_ref: '74000726'
name: Christ Chapel
state: idaho
county: ada
city: Boise
address: Broadway at Campus Dr.
gers_id: ad4d8790-ea5b-4a21-9dd2-25ff48c515e0
overture_version: 2
status: finished
held_reason: null
lon: -116.193871475
lat: 43.603203425
eave_height_m: 4.2
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000726.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000726.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000726
sculpt: sculpt.py
anchor:
  lon: -116.193871475
  lat: 43.603203425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002a317491670c5dc00d79baa937cd4540b8e52329690c5dc09c33a2b437cd454006df8f36690c5dc08c1cd8e033cd4540adca749e670c5dc068a219d533cd45402a317491670c5dc00d79baa937cd4540
  bbox:
  - -116.1939217
  - 43.6031443
  - -116.1938213
  - 43.6032625
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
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

# 74000726 — Christ Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"A white clapboard Gothic Revival church" with "single central tower" and slender spire; "small rectangular chancel" with own gable; tall Gothic nave windows. Photo: front tower, buttresses, finials, side nave windows.

## Match decision

Candidate 0 is named Christ Chapel, 7.8x12.9 m, dist 6.7 m; size/form converge with chapel+nave+chancel. Rejected Opaline Schoolhouse candidate 1 (17.6 m, different named building) and far unnamed candidates.
Anchor = footprint ring vertex-mean (-116.193871475, 43.603203425), never the NRHP point
(-116.19373898199996, 43.60322029800005). County verified Ada in matches record.
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 88.9 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 4.2 m / total 13.4 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.9, 0.88, 0.82, 1], roof [0.32, 0.3, 0.28, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Front taken as south end toward Campus Dr.; ell side/position from text/photo only; diamond lattice not modelled (plain sash rule).
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 74000726 Christ Chapel (stage-3)
Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Spire is a squat pyramid, not the slender octagonal spire of the photo
footprintProblem: none

Renders (+Z/-Z/+X/-X/plan/iso, z-buffered, texture-aware) show central front tower with cross and corner finials, steep nave gable, lower chancel gable and tall arched nave windows, matching the nomination ('white clapboard Gothic Revival', 'single central tower', 'small rectangular chancel', tall Gothic windows replaced 1876) and photo. Tower/door openings are shallow-pointed as documented, though door renders solid brown and tower louvers as dark arches. One nave side has three tall windows, the other two plus a dark ell-roof band. Wall texture is white clapboard with white/default factor (mean 0.84,0.82,0.77), roof dark; cream trim is confined to bands/finials, not blank volumes. Named footprint 7.8x12.9 m, model 8.4x13.8 m diagonal incl. buttresses, height 13.3 m; footprint fit good. 1,650 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.
