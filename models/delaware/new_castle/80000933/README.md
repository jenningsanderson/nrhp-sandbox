---
nrhp_ref: '80000933'
name: Monterey
state: delaware
county: new_castle
city: Odessa
address: N of Odessa on Bayview Rd.
gers_id: b35f0699-f13e-4a9a-8b65-3fd02a1fafcd
overture_version: 2
status: finished
lon: -75.6436087
lat: 39.49092505
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000933.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000933.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000933
anchor:
  lon: -75.6436087
  lat: 39.49092505
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000dcf63dea2fe952c0baa69b1fdabe43402d8d04bf32e952c0d2ba57f7d9be43400a2a4fc532e952c092a92798d6be434022e2e65432e952c0c860c5a9d6be4340c9c7934932e952c039c082ead5be4340f937c36831e952c039c082ead5be4340ede8c94631e952c046d09849d4be4340c95466ef31e952c046d09849d4be4340c95466ef31e952c0cab4ecffd2be4340352b36412fe952c035232823d3be43408e45894c2fe952c0a42ebe0dd6be43401de6cb0b30e952c06f7720fcd5be43401de6cb0b30e952c062670a9dd7be4340294f6a792fe952c0035fd1add7be4340294f6a792fe952c061bdf671d9be43406ab125f52fe952c061bdf671d9be4340dcf63dea2fe952c0baa69b1fdabe4340
  bbox:
  - -75.6437238
  - 39.4908142
  - -75.6435092
  - 39.4910316
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000933 — Monterey

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos facade viewed. Quoted: 'two-story, five bay house of full Georgian plan - center hall, double pile with an original ell to the rear and a frame, two-story addition to the extreme rear'; 'brick laid in common bond'; 'low hipped roof of metal with standing seams' over 'modillion block cornice'; 'Four chimneys rise, two each, from both sides of the interior walls of the main block... A fifth chimney rises from the south end wall of the ell'; 'windows are six-over-six... six feet in overall height'; centre door portico 'flat-roofed with a balustraded parapet' on piers/pilasters; identical east porch.

Identity confidence: confident. Chosen GERS b35f0699-f13e-4a9a-8b65-3fd02a1fafcd v2,
score 73.9, dist 21.1 m, area 332.7 m2,
Overture height 5.019821643829346, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Monterey",
evidence ['dist 21.1m', 'polygon-overlap 1.00 of footprint', "name-sim 1.00 'Monterey'"]. NRHP point [-75.64326688876051, 39.49080219188245] (never the anchor).
Match decision: Accept top candidate (score 73.9, exact name 'Monterey', dist 21.1 m, polygon-overlap 1.00). Footprint merged main+ell+addition: main block read as north block u-9.8..5.0, v0..11.6; ell as south-east block u-2..8.4, v-11.9..-2; frame addition SW u-5.5..-2, v-12.2..-7.9; connector/porch strip between, flagged.
Anchor = footprint ring vertex-mean (-75.6436087, 39.49092505), unverified.
No Mapillary used; NPS text/photos sufficient.

## Model / stages / heights

2-storey brick 5-bay Georgian double-pile house, low metal hip roof, 4+1 chimneys, balustraded flat portico + east porch, rear ell and frame addition.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 7.2 m, total 10.4 m. Eave 7.2 m from two storeys with 'eleven foot ceilings', low hip ridge 9.2 m, chimneys 10.4 m, Photo p.1; Overture height 5.02 m below eave, not used.
Uncertainties: unseen elevations follow the documented bay rhythm;
footprint_problem=merged — merged/oversize footprint portions are
modelled as lower inferred wings/extensions and flagged, not asserted as
nomination fabric. Status held pending independent judge.

## Judge reviews

Final scores: 4.0/3.5/4.0/3.5/3.5 = 3.7
Verdict: PASS
Largest discrepancy: The documented frame two-storey rear addition (and the walled connector/porch strip) are rendered in the same brick material as the main block, with no frame/clapboard differentiation.
footprintProblem: merged

Independent critical judge NJ14 (did not sculpt). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Renderer beige walls not penalised; materials judged from palette/baseColor/texture in sculpt.py (brick WALL [0.55,0.32,0.26], TEXTURE=brick, metal roof [0.38,0.40,0.42]).

Justification: Strong identity read: 2-storey five-bay Georgian double-pile main block under a low hip roof with cornice band, four main chimneys plus fifth on the ell, rear ell and extreme-rear addition, flat-roofed balustraded centre portico on columns and matching east porch — all per Sec.7/Photo p.1. Windows are regular but modelled ~2.4 m tall vs the documented six-foot sash, and shutters (panelled below, louvered above) and modillion detail are absent, capping openings/features. Merged footprint decomposition (main/ell/addition) is plausible and proportionate; the solid connector strip south of the main block is the weakest inferred volume.

Identity: Confident — exact Overture name "Monterey", polygon-overlap 1.00, Georgian form converges.
