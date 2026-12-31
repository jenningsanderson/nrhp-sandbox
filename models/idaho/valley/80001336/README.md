---
nrhp_ref: '80001336'
name: Long Valley Finnish Church
state: idaho
county: valley
city: Lake Fork
address: SE of Lake Fork
gers_id: 8336374f-5582-4296-93e6-f370f55bca64
overture_version: 1
status: finished
held_reason: null
lon: -116.0470877
lat: 44.8178201
eave_height_m: 3.9
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001336.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001336.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001336
sculpt: sculpt.py
anchor:
  lon: -116.0470877
  lat: 44.8178201
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000058569a9402035dc01f3af361ac6846402eeef5a402035dc0c985144db1684640b655ffd604035dc0e7ccd13eb1684640e0bda3c604035dc03d81b053ac68464058569a9402035dc01f3af361ac684640
  bbox:
  - -116.0471704
  - 44.817759
  - -116.0470325
  - 44.8179108
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 80001336 — Long Valley Finnish Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.


## Evidence (Section 7 read; nomination photos viewed)

1917 Long Valley Finnish Church: white frame, 8x8 ft enclosed entry north, 26x48 ft main hall four bays deep, tall transomed double-hung sash under molded heads, double entry doors with same molding, steep bracket-supported front-facing gable, tall slightly inset enclosed belfry with bell, shiplap siding, tin over shake roof, concrete stoop/iron rails, small shed storeroom east of entry, sanctuary south. Photo viewed from northeast: white church, belfry at north front, cemetery foreground (not modelled). NumCBldg 2 includes outhouse south, not modelled.

## Match decision

Top candidate score 38.6 at 1.4 m, 175.6 m2 16.6x10.6 m vs documented hall 14.6x7.9 m plus entry/storeroom; margin over two 63-67 m2 outbuildings NE/E rejected as ancillary. Chosen.
Anchor = footprint ring vertex-mean (-116.0470877, 44.8178201), never the NRHP point
(-116.04701795799997, 44.817864377000035). Chosen candidate score 38.6, dist 1.4 m,
area 175.6 m2, evidence ['dist 1.4m'].

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.6x10.6 m block on footprint axes (u at 91°), roof/tower massing per nomination.
2. Openings/features: doors/windows per Section 7/photos, offset from model centre.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 3.9 m / total 9.6 m from nomination form, documented dimensions
and photo proportion. Wall [0.93, 0.91, 0.86, 1], roof [0.55, 0.52, 0.48, 1], accent [0.42, 0.38, 0.34, 1], texture wood.
Gaps: Belfry is enclosed tower, not spire/statue; storeroom simplified east of entry. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 80001336

Independent critical judge (did not sculpt this model). Rendered rounds/stage-3.gltf at
4 rotations and compared against nomination Section 7 text and photos in the
cache-tranche2-3 evidence cache, plus the match record in README.md. Note: the
renderer's painter ordering/outlines and texture-based wall material obscure some
openings and wall colour; materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE
constants, openings from geometry calls. X/star outlines in the render are
triangulation/mullion artefacts, not scored as window design.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Footprint (16.6x10.6 m) is larger than documented 26x48 ft hall plus entry/storeroom, so plan is somewhat overscaled; bracketed gable and stoop rails simplified.
footprintProblem: none

White frame hall four bays deep with tall transomed sash, enclosed north entry, tall inset enclosed belfry (not a spire/statue), shed storeroom and steep tin roof match text and northeast photo.
