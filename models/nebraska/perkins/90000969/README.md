---
nrhp_ref: '90000969'
name: Perkins County Courthouse
state: nebraska
county: perkins
city: Grant
address: Lincoln St. between 2nd and 3rd Sts.
gers_id: f819a51b-a14a-414a-ad2d-ba5d22575a49
overture_version: 2
status: finished
held_reason: null
lon: -101.72720263
lat: 40.8414116
eave_height_m: 10.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000969.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000969.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000969
sculpt: sculpt.py
anchor:
  lon: -101.72720263
  lat: 40.8414116
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ae2afbae886e59c0d84eef3db76b44406b436a7f8c6e59c067adb200b76b4440ca1d914a8c6e59c0c42a3982af6b4440d8648d7a886e59c035cc75bfaf6b4440ae2afbae886e59c0d84eef3db76b4440
  bbox:
  - -101.7273253
  - 40.8412936
  - -101.72708
  - 40.8415296
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 43eb630e-a45b-4171-8ae2-4ed56d41ab99
  judge_agent: 9aef2fda-54e7-4574-ad8b-9eb0b5d1b088
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000969 — Perkins County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + Photos 1-2 viewed (E facade; S+W facades). Three-story Classical Revival County Citadel, light tan face brick, rusticated ground floor on small stone foundation, water table, flat roof, moulded cornice + brick parapet with panels, prominent east entry pavilion with pairs of fluted engaged columns, carved eagle at parapet, deeply recessed entry, two-globe lion-head wall lights, stone trim/sills. Two large window bays flank principal entrance on all floors; other facades five bays separated by paired/single pilasters. Windows originally multi-divided (later glass-block infill); fire escape on south facade not original (omitted).

## Match decision

Chosen GERS `f819a51b-a14a-414a-ad2d-ba5d22575a49` v2, score 115.0, dist 0.0 m,
area 499.6 m², sources OpenStreetMap, Microsoft ML Buildings. Score 115.0, point-in-footprint, exact name 'Perkins County Courthouse', margin 82 over 59.7m2 neighbour; 19.6x25.3m rectangle fits east five-bay front. Identity confident.
Anchor = footprint ring vertex-mean (-101.72720263, 40.84141160), never the NRHP point
(-101.72729681499999, 40.84131783000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.6×25.3 m frame (u at 2.4°),
   roof/massing per nomination and photos (see sculpt.py docstring).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, columns/porch/canopy/signage/chimneys/steps
   as documented; lettering not modelled.

Heights eave 10.6 m / total 11.2 m. Eave 10.6m/total 11.2m from three-story form + photo proportion; Overture height 9.08m not used as total.
Palette wall [0.72, 0.6, 0.45], roof [0.32, 0.32, 0.34], accent [0.2, 0.23, 0.27],
texture brick, from evidence above. Gaps/inference are flagged in
held_reason, evidence and match decision; unseen elevations follow the
documented rhythm.

## Judge reviews

# Judge — 90000969 Perkins County Courthouse (independent judge ne1-4, did not sculpt)

Scores: 4/4/3/4/5 = 4.00
Verdict: PASS
Largest discrepancy: Paired/single pilasters between bays, parapet panels and the rusticated ground-floor treatment are absent/simplified, and the carved eagle is a plain parapet block.
footprintProblem: none

Evidence checked: nomination Section 7 text and Photos 1-2 in cache-ne1-4 (east facade; south/west with fire escape), candidate render via pipeline/render_gltf_png.py, sculpt.py/README.
Critique: Three-story flat-roof Classical Revival block at eave 10.6 m reads correctly; east entry pavilion with paired columns (four modelled), recessed centre door, two large bays flanking it on all floors, and five regular bays on other facades match Section 7. Water table, moulded cornice band, stone foundation band and light-tan brick palette are present. Deductions: no pilaster rhythm articulating the bays, parapet is a plain cornice/roof slab without panels, ground floor is not rusticated beyond the foundation band, entry lights/eagle are token geometry, and secondary doors on north/south/west are inferred rather than documented. Window regularity is good — regular multi-divided bays, no irregular/overlapping openings; silhouette check: eagle correctly a parapet block, not a spire/statue, no invented chimneys/dormers/signage. Fire escape correctly omitted as non-original. Match is strong: point-in-footprint, exact name, 19.6x25.3 m rectangle fits the east front.
