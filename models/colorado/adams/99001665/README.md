---
nrhp_ref: 99001665
name: Union High School
state: colorado
county: adams
city: Westminster
address: 3455 W. 72nd Ave.
gers_id: ba078ed6-c728-4c6e-a498-fad30b71f24f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.03277028333333
lat: 39.82763668333333
eave_height_m: 8.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001665.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001665.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001665
sculpt: sculpt.py
anchor:
  lon: -105.03277028333333
  lat: 39.82763668333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000037d224f12425ac0bd6e1118ebe94340eb3a545312425ac0e479ba04f1e94340164218891a425ac097804ef7f0e943400a21318b1a425ac065c22ff5f3e94340af5692e11d425ac0e84427f0f3e94340095adcda1d425ac05e38c604ebe94340037d224f12425ac0bd6e1118ebe94340
  bbox:
  - -105.0330738
  - 39.8274847
  - -105.0323675
  - 39.8277575
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001665 — Union High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed in sheet batch (facade))

Two-story irregular L-plan about 210×115 ft, 1929 original east + 1939 gym/classroom west. Blonde wire-cut brick, dark-brown brick coping/rowlock sills/belt courses, diamond diapering in facade parapet. Symmetrical south facade central entry bay with setback pilasters extending above parapet in stepped pattern, arched entry with terra-cotta diamond, double window above; inside bays paired windows each story, outside bays five windows per floor.

## Match decision

Point-in score 90.0, margin 58.8; footprint 60.3×30.1 m close to text L-plan envelope.
Chosen GERS `ba078ed6-c728-4c6e-a498-fad30b71f24f` v2, score 90.0, dist 0.0 m,
area 1387 m², sources OpenStreetMap, Microsoft ML Buildings, Overture height 5.862236976623535.
Anchor = footprint ring vertex-mean (-105.03277028333333, 39.82763668333333), never the NRHP point [-105.03278982899997, 39.827643873000056].

## Model / stages / palette / heights

1. Massing: footprint-rooted 60.3×30.1 m block (u at 0.2°, front S), 2-story flat-roof L approximated rectangle, stepped entry pilasters.
2. Openings/features: paired + five-window bays, central arched entry.
3. Refinement: dark belt/parapet bands, pilasters.

Heights eave 8.4 m / total 9.4 m — Eave 8.4m/total 9.4m parapet; Overture 5.86m low.
Gaps/inference: L-plan notch and gym volume simplified; lettering omitted. Mapillary not used.

## Judge reviews

# Independent judge — adams/99001665

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2/3/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Flat roof/L-plan rendered as long hip-roof rectangle; stepped entry pilasters/diamond diapering not legible.
footprintProblem: none
Pass bar: mean>=3.5, no category<3, footprint>=3.
