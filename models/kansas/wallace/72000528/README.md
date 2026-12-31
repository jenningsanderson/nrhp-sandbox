---
nrhp_ref: '72000528'
name: Pond Creek Station
state: kansas
county: wallace
city: Wallace
address: E of Wallace on U.S. 40
gers_id: 8f770a6f-e478-48f1-807d-a82c841180f9
overture_version: 1
status: finished
held_reason: null
lon: -101.58324635
lat: 38.9103579
eave_height_m: 5.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000528.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000528.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000528
sculpt: sculpt.py
anchor:
  lon: -101.58324635
  lat: 38.9103579
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c9101148536559c009c7873485744340c9101148536559c0b460980288744340ab50ee88546559c0b460980288744340ab50ee88546559c009c7873485744340c9101148536559c009c7873485744340
  bbox:
  - -101.5832846
  - 38.9103151
  - -101.5832081
  - 38.9104007
publishable: true
footprint_problem: too-big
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
  sculptor_agent: d25f214a-7771-4765-8e16-73aa24455f7c
  judge_agent: 8aeb3918-cebe-450b-83a8-64b4b02f9ec3
  fix_agent: e848a3b1-cd2c-4b5b-b193-53d2331f43e5
  rejudge_agent: fc733223-fb15-443a-82ec-89ee56b0bb63
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000528 — Pond Creek Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed (front gable elevation). 1865 Butterfield Overland Dispatch station, two-story frame approx. 16x32 ft, vertical yellow-pine siding with battens, four front windows plus double door with transom, simple gable roof wood shingles, red paint white trim, sign board between floors, small high side window.

## Match decision

Chosen score 36.5, dist 3.5 m, area 63.1 m2, bbox 6.6x9.5 m; margin 6.2 over 85.9 m2 neighbour at 9.7 m (rejected squarer/oversize vs 4.9x9.8 m documented) and Fort Wallace Museum 1026.7 m2 at 12.5 m explicitly rejected as wrong building. Depth matches 32 ft; width oversize flagged, identity confidence moderate-high.
Anchor = footprint ring vertex-mean (-101.58324635, 38.91035790), never the NRHP point
(-101.58321264999995, 38.91043194900004).

## Model / stages / palette / heights

1. Massing: 6.6x9.5 m two-story block, front-gable roof ridge N-S. 2. Openings: front double door/transom, 2+2 front windows, sparse side windows, rear door/window inferred. 3. Refinement: sign board (lettering not modelled), batten strips, skirt band, steps. Palette red siding / gray-brown shingle / white trim. Heights eave 5.4 / total 7.6 m. Mapillary not used; NPS text/photos sufficient.

5. Stage-5 fix (round 2, `rounds/stage-5.gltf` = candidate): building modelled at documented 16 ft (4.9 m) front width centred in 6.6 m oversize footprint, depth 9.5 m retained, so front bays/sign read narrow two-story as documented; batten strips extended to side walls. Regression vs stage-3: openings/sign/steps unchanged.

## Judge reviews

# Judge review — 72000528

Scores: 3/4/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: footprint/model width 6.6 m vs documented 16 ft (4.9 m) front makes the narrow two-story station squat and spreads the front bays
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3. Independent judge, stage-3 candidate.gltf render compared with nomination Section 7 and cached photos; sculpt.py not edited.

Evidence: Section 7 + front photo (pond-ph-1) vs render-72000528. Front double door/transom, 2+2 windows, sign board between floors, steps and small high side window match; sign lettering absent (blank board), battens only on front, extra side/rear windows inferred. Red siding WALL=[0.45,0.16,0.12] with white trim and brown shingle roof matches text (render texture washed out). Depth 9.5 m matches 32 ft but width is ~35% oversize, hence footprint fit 2 despite score 36.5/dist 3.5 m and correct rejection of museum neighbour. Regression/detail: front openings regular and symmetric; sign board present without lettering, no chimney/dormer documented or modelled.

## Re-judge — stage-5 (independent)
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: sign board remains blank (lettering not modelled) and rear/side openings are partly inferred, though documented 16 ft front width now reads correctly
footprintProblem: too-big

Order massing/openings/features/materials/footprint. Stage-5 render vs Section 7 + front photo: narrow two-story front-gable station at documented 4.9 m width centred in 6.6 m oversize footprint, depth retained; double door/transom, 2+2 front windows, sign between floors, steps, small high side window, battens now on sides. Red WALL=[0.45,0.16,0.12]/white trim/brown shingle matches text. Regression vs stage-3: openings/sign unchanged, regular symmetric bays, no chimney/dormer documented or added.
