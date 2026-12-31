---
nrhp_ref: '82000288'
name: Paris Lumber Company Building
state: idaho
county: bear-lake
city: Paris
address: Main St.
gers_id: 0ea5d5dd-80a0-419f-b391-d90b978b2131
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.40136625
lat: 42.223147
eave_height_m: 4.2
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000288.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000288.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000288
sculpt: sculpt.py
anchor:
  lon: -111.40136625
  lat: 42.223147
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f486fbc8add95bc052b648da8d1c45400cc9c9c4add95bc03201bf46921c4540ec134031b2d95bc0037d224f921c4540ec134031b2d95bc02332ace28d1c4540f486fbc8add95bc052b648da8d1c4540
  bbox:
  - -111.401501
  - 42.223079
  - -111.401231
  - 42.223215
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000288 — Paris Lumber Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Paris Lumber Company ca.1918 Main St: south frame showroom/office stuccoed stylized false front east, parapeted pentagonal gable centred above square side wings, centred entry flanked display windows, bold painted contrasting blocks articulating facade, open lumber rack extending west behind, narrow yard north closed by tall picket gate, separate clapboard false-front lumber shed north not in this footprint. Sign lettering not modelled. Photo from northeast.

## Match decision

Chosen 0ea5d5dd v2 score39.3 dist0.7m area332m2 22.2x15.1m showroom/rack/yard envelope; north shed is separate candidate 17e71cef, flagged not modelled, hence one-of-several. Remainder demoted to plinth.
Anchor = footprint ring vertex-mean (-111.40136625, 42.223147), never the NRHP point
(-111.40122317599997, 42.223108540000055).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 4.2 m / total 6.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.82, 0.78, 0.7, 1], roof [0.4, 0.38, 0.35, 1],
accent [0.1, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Rack openness simplified to posts+roof; painted-block pattern as trim/accent panels only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000288

Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: The parapeted pentagonal false front does not read: it is stepped blocks pierced by three invented black squares, with none of the bold painted contrasting blocks.
footprintProblem: one-of-several

Showroom with centred entry flanked by display windows, open rack extending west on posts, and picket gate north are present in outline, and the north lumber shed is a separate footprint (one-of-several, not a cap). But display windows are huge black slabs, the rack is an oversized flat canopy, stucco/ashlar texture lacks the documented polychromy, and the cream yard plinth dominates the plan. Held on quality, not footprint identity.

## Fix round (stage-5)

Pentagonal false front rebuilt as a true flat parapeted pentagon; three black squares replaced by flush painted contrasting blocks with pale outlines (central pentagonal panel + side blocks, no sash/frames); sign panel added, display windows mullioned/framed, rack canopy shortened, yard plinth quiet ground-tone 0.35 m.
Scores/verdict above unchanged; separate re-judge follows.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: The dark yard plinth and long rack canopy dominate plan and side elevations, dwarfing the showroom; the painted contrasting blocks read as plain dark panels and the sign panel is blank.
footprintProblem: one-of-several

Fix verified: true flat parapeted pentagonal false front, flush painted blocks with pale outlines replacing the three black squares, sign panel added, display windows mullioned/framed, rack shortened and plinth lowered to quiet ground tone. East facade disposition (centred entry, flanking display windows, picket gate) matches the photo and the separate north shed remains one-of-several, not a cap; held on footprint dominance and plain feature treatment, no regression.
