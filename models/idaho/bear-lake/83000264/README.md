---
nrhp_ref: '83000264'
name: Innes, Kate, House
state: idaho
county: bear-lake
city: Paris
address: 100 E. 2nd, South
gers_id: 1dc0fdf1-5a47-4cd5-a393-0d13cfeddfd2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.39819025
lat: 42.2222635
eave_height_m: 3.2
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000264.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000264.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000264
sculpt: sculpt.py
anchor:
  lon: -111.39819025
  lat: 42.2222635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000793f6ebf7cd95bc01a1a4f04711c4540804a95287bd95bc01a1a4f04711c4540978c63247bd95bc0177e703e751c4540793f6ebf7cd95bc0177e703e751c4540793f6ebf7cd95bc01a1a4f04711c4540
  bbox:
  - -111.398239
  - 42.222199
  - -111.398141
  - 42.222328
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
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

# 83000264 — Innes, Kate, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"squarish, classical cottage" low hip-and-ridge roof short ridge front-to-back, inset porch, near-symmetrical facade, eight-light entry slightly left of center, single windows either side, four battered squared Doric porch columns, frieze/slat band, three west windows, two east, single brick chimney left of ridge, shiplap, low poured foundation. Photo view from north.

## Match decision

Nearest candidate 1.2m, 8.1x14.3m area114.6m2; square cottage+inset porch depth fits. Next 28.9m rejected.
Anchor = footprint ring vertex-mean (-111.39819025, 42.2222635), never the NRHP point
(-111.39812769599996, 42.22221872600005).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 3.2 m / total 6.3 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.85, 0.78, 1], roof [0.3, 0.28, 0.26, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Slat band represented by trim band.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 2/3/2/4/2 = 2.60
Verdict: HELD
Largest discrepancy: Elongated 8.1x14.3m mass with long ridge and no inset porch/columns, against the documented squarish cottage with short front-to-back ridge
footprintProblem: wrong-shape
Facade door flanked by single windows and side window counts (three west, two east) are present, but the footprint aspect and model depth contradict 'squarish' and the four battered Doric porch columns/inset porch in text and photo are absent. Identity is likely; shape is not.
Fix round (stage 5): squarish 7.8x8.5m cottage inset in the long outline on a low quiet plinth, short front-to-back hip ridge, inset north porch with four battered Doric columns (base/shaft/capital) and frieze band. Scores/verdict unchanged; awaiting separate re-judge. Wrong-shape footprint cap may remain.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Elongated 8.5x14.4m footprint/plinth tail against the documented squarish cottage, despite the inset squarish block
footprintProblem: wrong-shape
North elevation and NE iso now show the inset porch, four battered columns (flush-toned in elevation, clear in iso), frieze band, near-symmetrical door/windows, short front-to-back hip ridge, three west/two east windows and chimney, matching text/photo; no regression. The wrong-shape footprint cap remains, so HELD.
