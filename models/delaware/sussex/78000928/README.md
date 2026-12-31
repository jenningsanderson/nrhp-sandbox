---
nrhp_ref: '78000928'
name: Hearn and Rawlins Mill
state: delaware
county: sussex
city: Seaford
address: N of Seaford on U.S. 13A
gers_id: 17da8cfb-b1b5-4b43-ad84-11e77da65d25
overture_version: 4
status: held
lon: -75.59373904
lat: 38.67886598
eave_height_m: 8.8
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000928.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000928.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000928
anchor:
  lon: -75.59373904
  lat: 38.67886598
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000001814bcd7ffe552c00e3edef5e3564340d7c8096effe552c0343ad67be056434042548616fee552c0ce88d2dee0564340603c8386fee552c02033068ce45643409652e119fee552c038a3e6abe45643409cf80f8efee552c0897b2c7de856434053fbbec900e652c0000eebd7e7564340e8d19edc00e652c00cfe2378e8564340703c444802e652c0cbb2710ee8564340f922ebba01e652c0f743c769e35643401814bcd7ffe552c00e3edef5e3564340
  bbox:
  - -75.5938893
  - 38.6787257
  - -75.5936333
  - 38.67897
publishable: false
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 32aa2aba-c63d-415a-9137-d496c17638be
  judge_agent: cd9aa44a-f7da-46f0-830a-2b9b51e9172a
  fix_agent: 53930a0e-a005-4d96-916d-1d2690e7c1e4
  rejudge_agent: 246af7cb-60d0-4056-816f-718d7146d3fc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000928 — Hearn and Rawlins Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Sec.7: 'The mill and two warehouses are frame buildings, sheathed in metal, on brick footings. They stand on the dam... Two overshot iron wheels, installed in 1912, still provide the power' and 'main entrance of the mill, which is protected from the elements by a metal canopy.' Photos 1 (SW), 2 (NW), 3 (east) show tall metal-clad main block with roof monitor, lower connecting shed, 1.5-story gabled warehouse and silo; Photos 4-5 overshot wheels under building (not modelled, below floor), 6-8 interior machinery.

Match decision: Top candidate chosen (score>=34): GERS 17da8cfb-b1b5-4b43-ad84-11e77da65d25 v4, score 36.7, dist 3.3 m, area 371.6 m2, Overture height 4.99 m, unnamed Microsoft ML footprint. T-shape read as main mill (N/W) + warehouse leg (SE); second warehouse may be merged into the main block outline. Footprint problem: merged complex, anchor unverified.
Identity confidence: probable — nearest footprint at NRHP point, form/size consistent with mill+warehouse complex; no name/address corroboration in Overture.
NRHP point [-75.59382454699994, 38.678996281000025] (never the anchor). Anchor = footprint ring
vertex-mean (-75.59373904, 38.67886598), unverified. No Mapillary used;
NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: metal palette, trim bands, and documented
   features (see sculpt.py); lettering/signage not modelled.

Heights: eave 8.8 m, total 13.2 m. Main mill eave 8.8/ridge 11.0/monitor 13.2 m from Photos 1-3 proportions (tall metal-clad block + roof monitor); warehouse eave 3.4/ridge 5.8 m. Overture height 4.99 m is a footprint-average, not used as total.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Render checked against nomination
photos; obvious errors fixed before stage-3.

Stage-5 fix (2026-12-30): roof monitor shrunk 7.0x4.5 m -> 4.0x2.7 m and lowered (walls 10.4-12.3, roof to 12.8, vent to 13.2 total) per Photos 1-3 small cupola-like monitor; grain bin moved out of the warehouse roof to the front yard right of the entrance (u2.5,v-8.6, r1.4, cone top 3.8) as in Photo 1, where it is documented - judge's 'undocumented/piercing' was placement, not existence; diagonal auger chute added on east wall per Photo 3 (stepped boxes, v-3..4.2, h5.2..9.3). Regression: no other massing/openings changed, window rhythm untouched. Render checked: monitor now small on ridge, no silo through warehouse roof (bin occluded by warehouse in iso view), chute segments on east wall. Merged-footprint caveat unchanged.

## Judge reviews

Final scores: 3.0/2.5/2.5/3.5/2.5 = 2.8
Verdict: HELD
Largest discrepancy: Undocumented silo pierces the warehouse roof and the roof monitor is grossly oversized versus Photos 1-3.
footprintProblem: merged

Scores are massing/openings/features/materials/footprint. Separate critical judge; did not sculpt. Compared README+sculpt.py, fresh render of candidate.gltf, nomination text and Photos 1-3 (exterior) in cache-S2A.
Justification: Tall metal-clad main block, lower warehouse leg, connecting shed, entrance canopy and grey metal palette broadly capture the complex, but proportions are bloated and regularised: the monitor is far larger than the small cupola-like monitor in the photos, openings are sparse/invented in rhythm, the diagonal chute and second warehouse are absent, and a silo with no photographic/textual evidence is planted through the warehouse roof (visible in render). Overshot wheels are below floor and reasonably omitted. Footprint is a merged mill+warehouse complex (371.6 m2, score 36.7), so splits are conjectural.
Identity: probable — nearest footprint at the NRHP point and form/size fit the mill complex, but no name/address corroboration; identity not proven.

## Re-judge stage-5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/2.5/3.0/3.5/2.5 = 3.0
Verdict: HELD
Largest discrepancy: Merged footprint still forces a bloated 19x17 m main block with sparse invented openings and no distinct second warehouse.
footprintProblem: merged
Justification: Stage-5 fix verified in fresh render (candidate=stage-5): monitor now small cupola-like block on ridge per Photos 1-3, grain bin relocated out of warehouse roof to front yard (occluded in iso view, present in sculpt.py), diagonal auger chute added on east wall as stepped dark boxes. No regression in warehouse/canopy/metal palette. Remaining: openings rhythm largely invented/sparse vs photos, main-block proportions bloated, second warehouse not distinct, chute reads as coarse steps. Footprint unchanged merged mill+warehouse complex, so footprint <3 and openings <3 bar PASS despite improvement from 2.8.
Identity: probable — nearest footprint at NRHP point, form/size fit mill complex; no name/address corroboration.
