---
nrhp_ref: '79000768'
name: Bown, Joseph, House
state: idaho
county: ada
city: Boise
address: 2020 E. Victory Rd.
gers_id: d3628883-6e05-48fc-bb83-6e954bee6c53
overture_version: 2
status: finished
held_reason: null
lon: -116.157346425
lat: 43.575869
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000768.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000768.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000768
sculpt: sculpt.py
anchor:
  lon: -116.157346425
  lat: 43.575869
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000154d0c6e100a5dc0b5da68a5b5c9454044f98216120a5dc072834655b8c94540a3e47a80130a5dc008ed3081b6c945408059ebd5110a5dc04b4453d1b3c94540154d0c6e100a5dc0b5da68a5b5c94540
  bbox:
  - -116.1574403
  - 43.5758001
  - -116.1572528
  - 43.5759379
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

# 79000768 — Bown, Joseph, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story sandstone house, hipped roof, three bays wide and two bays deep, double-hung sash with sandstone frames/sills, present front porch; rear porch and cupola no longer extant. Photo front from southwest.

## Match decision

Candidate 0 named Joseph Bown House, dist 2.6 m, 12.2x9.3 m, 2 floors. Rejected large merged candidate 1 and far houses.
Anchor = footprint ring vertex-mean (-116.157346425, 43.575869), never the NRHP point
(-116.15743091399997, 43.57591910000008). County verified Ada in matches record.
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -47.9 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 6.2 m / total 9.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.68, 0.6, 0.5, 1], roof [0.42, 0.4, 0.38, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Porch form from photo; cupola/rear porch omitted as not extant at nomination.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 79000768 Bown, Joseph, House (stage-3)
Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Front porch is a thin flat slab on thin posts
footprintProblem: none

Two-storey sandstone house, hipped roof, three bays wide by two deep (diagonal projections combine front+side), double-hung sash proportions, front porch and chimney, matching nomination/photo; cupola/rear porch correctly omitted as not extant. Named footprint 12.2x9.3 m, height 9.0 m. Stone texture colour good (mean 0.67,0.59,0.49), roof grey-brown, cream trim confined to porch posts/base. Windows are plain dark sash and porch is simplified, but no invented fenestration or blank secondary volumes. 1,638 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.
