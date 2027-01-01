---
nrhp_ref: 79000572
name: Westminster University
state: colorado
county: adams
city: Westminster
address: 3455 W. 83rd Ave.
gers_id: a3396b2a-f76e-4b8f-b20c-a05f9231aa97
overture_version: 2
status: finished
held_reason: null
lon: -105.03199348000001
lat: 39.84730562
eave_height_m: 13.5
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000572.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000572.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000572
sculpt: sculpt.py
anchor:
  lon: -105.03199348000001
  lat: 39.84730562
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000ad94545c0b425ac0c46570ef75ec4340d3f8855712425ac06a90381a76ec43403e50b86812425ac0c7212c746fec4340b99e32480b425ac08c378d486fec434065a0d7440b425ac038d7d58970ec43401f3f654609425ac0145d177e70ec4340376a2a3009425ac07b93951579ec4340d72da7a90a425ac04b0ff91d79ec4340bfebd8ad0a425ac0a5187b8a77ec4340c5d622580b425ac08dd6ac8e77ec4340ad94545c0b425ac0c46570ef75ec4340
  bbox:
  - -105.0323736
  - 39.8471461
  - -105.0318108
  - 39.8474462
publishable: true
footprint_problem: L-shaped outline; main block + towers modelled within
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 79000572 — Westminster University

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos viewed (south + SE facades))

Irregular four-story sandstone structure, six-story tower on south side, south facade twenty-two bays, east ten, west eight. Four- and six-story towers with pyramidal roofs flanked by crenellated turrets, conical-roof two-story towers at facade ends, Roman arcade centre, massive Roman-arch entrances at tower bases and east projection. Double-hung windows with leaded transoms, dentil entablature, corbelled machicolations at roofline.

## Match decision

Point-in + name-sim Westminster Castle, score 106.2, no near rival. Outline is L-shaped (47.6×33.2 m envelope); main 37×23 m block modelled with east tower mass inside footprint.
Chosen GERS `a3396b2a-f76e-4b8f-b20c-a05f9231aa97` v2, score 106.2, dist 0.0 m,
area 1131 m², sources OpenStreetMap, Microsoft ML Buildings, Overture height 7.534712791442871.
Anchor = footprint ring vertex-mean (-105.03199348000001, 39.84730562), never the NRHP point [-105.03198066799996, 39.84728617900004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 37.0×23.0 m block (u at -0.9°, front S), 4-story main block, 6/4-story pyramidal towers, conical end turrets.
2. Openings/features: arcade arches, regular sash rows, arched entrances.
3. Refinement: dentil band, turrets, machicolation band.

Heights eave 13.5 m / total 24.0 m — Eave 13.5m (4 stories), total 24m 6-story tower pyramid, photo proportion; Overture 7.53m not credible for 4-6 stories.
Gaps/inference: East wing/turret detail simplified; bay count reduced to rhythm. Mapillary not used.

## Judge reviews

# Independent judge — adams/79000572

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: 22-bay south facade reduced to rhythm, L-shaped east wing/turrets simplified inside outline.
footprintProblem: L-shaped outline; main block + towers modelled within
Pass bar: mean>=3.5, no category<3, footprint>=3.
