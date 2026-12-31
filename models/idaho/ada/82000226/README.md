---
nrhp_ref: '82000226'
name: Morris Hill Cemetery Mausoleum
state: idaho
county: ada
city: Boise
address: Morris Hill Cemetery
gers_id: 4dca9449-87b3-40a5-af8a-23234c6daaff
overture_version: 2
status: finished
held_reason: null
lon: -116.230345
lat: 43.607329
eave_height_m: 5.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000226.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000226.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000226
sculpt: sculpt.py
anchor:
  lon: -116.230345
  lat: 43.607329
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b857e6adba0e5dc06bd44334bacd4540bc783f6ebf0e5dc0f06b2409c2cd4540508e0244c10e5dc027158db5bfcd45404c6da983bc0e5dc0a27dace0b7cd4540b857e6adba0e5dc06bd44334bacd4540
  bbox:
  - -116.230546
  - 43.607174
  - -116.230144
  - 43.607484
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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

# 82000226 — Morris Hill Cemetery Mausoleum

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"117-foot-ten-inch-by-42-foot-eight-inch laterally oriented, reinforced-concrete building, its plain unfenestrated surfaces jointed to resemble stone block" "single opening in the front elevation is the entrance, centered and recessed in an outset ensemble" end stained glass, rear stained light, flat roof, piers cresting above central bay. Photo view from east.

## Match decision

Chosen 4dca9449 v2 dist4.3 area422m2, 35.4x12.2m vs documented 35.9x13.0m; all other candidates >470m away rejected.
Anchor = footprint ring vertex-mean (-116.230345, 43.607329), never the NRHP point
(-116.23010357799996, 43.607270561000064).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -48° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone/brick walls
   meet shingle/stucco gables (roof material for shingle, never cream trim as wall).

Heights eave 5.6 m / total 7.4 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.78, 0.74, 0.66, 1], roof [0.5, 0.5, 0.48, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Stained glass shown as plain dark sash; rib detail simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000226 Morris Hill Cemetery Mausoleum (stage-3)
Scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Entry piers are bridged by a cream trim slab and stained glass is plain dark sash, simplifying the tri-sected recessed ensemble.
footprintProblem: none
Evidence: NPS: 117'10"x42'8" (35.9x13.0 m) plain unfenestrated concrete-block-jointed mausoleum, centred recessed entry in outset ensemble, piers cresting above central bay, tall end stained glass, large rear stained light, flat roof. Render matches long blank wings, flat parapet, centred double doors/sidelights/transom, end and rear lights; 34.8x12.0 m model vs 422 m2 footprint is close. Candidate==stage-3.
