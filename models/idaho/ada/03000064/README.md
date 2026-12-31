---
nrhp_ref: '03000064'
name: Anduiza Hotel
state: idaho
county: ada
city: Boise
address: 619 Grove St.
gers_id: 14608468-1ce4-4f43-b8c6-399fad54840d
overture_version: 1
status: finished
held_reason: null
lon: -116.2028784142857
lat: 43.613874228571426
eave_height_m: 5.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000064.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000064.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000064
sculpt: sculpt.py
anchor:
  lon: -116.2028784142857
  lat: 43.613874228571426
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000d2fa0049fd0c5dc023f02ce68cce4540d3d22698fb0c5dc0f8ee456a90ce45402179420af90c5dc0a7c98cb795ce454039a407f4f80c5dc0b32f8feb95ce4540c1da62c8fb0c5dc053bfc1cd98ce45407f8978ebfc0c5dc0366acf7696ce454095ede824000d5dc0167ebacb8fce4540d2fa0049fd0c5dc023f02ce68cce4540
  bbox:
  - -116.2031338
  - 43.6136749
  - -116.2026949
  - 43.6140382
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000064 — Anduiza Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"single-story Commercial Style brick building faces north on Grove, built to property lines .15 acre, concrete foundation; fronton/pelota court roof higher than front parapet; recessed entry right of center glazed door glass-block sidelights, nine front bays, three former boarding doors infilled glass block/brick, five sash windows concrete sills, concrete belt course, five ventilation windows, stepped brick cornice/corbels, parapet pediment low slopes; west solid brick mural wall, south concrete massing, rear brick/concrete two sash relieving arches, chimney at joint, fronton flat/sloped roof above boarding rooms." Photo facade + raised roof behind.

## Match decision

Named candidate 'Anduiza Fronton' 5.9m, area634.9m2 vs documented .15 acre=607m2, rotated polygon; nearer unnamed fragments 330-334m2 rejected as partial neighbouring masses. Rectangle inset in rotated frame, remainder plinth.
Anchor = footprint ring vertex-mean (-116.2028784142857, 43.613874228571426), never the NRHP point
(-116.20263046799994, 43.613925520000066).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 55 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 5.2 m / total 8.2 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.62, 0.36, 0.28, 1], roof [0.45, 0.46, 0.45, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Mural/glass block/corbels simplified; fronton roof as raised sloped mass.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/2/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Fronton roof is a thin floating slab overshooting the parapet; nine-bay front openings sparse and underscaled
footprintProblem: none
Named 'Anduiza Fronton' candidate and 635m2 area against documented 0.15 acre (607m2) establish identity, so the rotated property-line polygon is not judged wrong-shape; brick parapet massing is present but fronton and bay rhythm fail against text/photo.
Fix round (stage 5): fronton rebuilt as brick walls rising behind the parapet with the sloped roof seated on them (no floating slab, no overshoot); nine-bay front at full scale (3 infilled boarding doors, recessed entry with sidelights, 5 sash windows, vent row, pilasters). Scores/verdict unchanged; awaiting separate re-judge.

Final scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Fronton roof reads flatter than the raised sloped roof in the photo and the block is inset in a rotated outline
footprintProblem: none
True front view (perpendicular to the rotated facade) shows nine full-scale bays: infilled boarding doors, recessed entry with sidelights right of centre, sash windows, vent row, pilasters, belt course and parapet; brick fronton walls rise behind the parapet with the sloped roof seated on them, no floating slab or overshoot in front/ends/plan/iso. Named candidate and area against documented 0.15 acre establish identity; no regression.
