---
nrhp_ref: 80000414
name: Parker's Store
state: new-hampshire
county: hillsborough
city: Goffstown
address: W of Goffstown on NH 114
gers_id: 4d20ee3e-b8bd-46e2-8252-16f1381214ea
overture_version: 2
status: finished
held_reason: null
lon: -71.62794157142856
lat: 43.02633864285714
eave_height_m: 6.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000414.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000414.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000414
sculpt: sculpt.py
anchor:
  lon: -71.62794157142856
  lat: 43.02633864285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000007daf21382ee851c07cef6fd05e834540067fbf982de851c0f9dc09f65f834540d0d556ec2fe851c0e509849d62834540f96871c630e851c00457790261834540d5928e7230e851c0100533a6608345403a58ffe730e851c016f6b4c35f834540e0d8b3e732e851c00fd1e80e6283454080b6d5ac33e851c06f0d6c9560834540c3f352b131e851c047ae9b525e83454069a8514832e851c09b3c65355d8345407c61325530e851c04359f8fa5a834540be840a0e2fe851c07d23ba675d834540a19fa9d72de851c04ed367075c83454001c287122de851c0ee96e4805d8345407daf21382ee851c07cef6fd05e834540
  bbox:
  - -71.628154
  - 43.026214
  - -71.627751
  - 43.026447
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 80000414 — Parker's Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Rectangular 36x43ft two-story+attic store, moderate gable, SW gable facade to North Mast Rd, one-story open porch full front slightly-pitched hip on four cylindrical Doric columns, three asymmetrical bays door/door/large 8/8, three 12/8 above, small 12/8 gable, side 8/8 and doubled/single 12/8, louvered shutters, white clapboard watertable/cornerboards, boxed cornice returns, granite foundation, metal standing-seam roof, two brick chimneys; flanked one-story gabled sheds perpendicular (SE two-bay rolling door, west four open bays). Photos facade+sheds, facade+SE side.

## Match decision

confident: score40 dist0 area401 point-in-footprint incl sheds; main 11x13.1m from stated 36x43ft. Chosen GERS `4d20ee3e-b8bd-46e2-8252-16f1381214ea` v2, score 40.0,
dist 0.0 m, area 400.8 m². Anchor = footprint ring vertex-mean
(-71.62794157142856, 43.02633864285714), never the NRHP point [-71.62783184299997, 43.02626504800003].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at -25.2°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/columns/balustrade, tower/
   dormer/steps as documented; lettering not modelled.

Heights eave 6.5 m / total 9.5 m from nomination form and
photo proportion. Unseen elevations follow documented rhythm; gaps flagged in
match decision. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80000414 Parker's Store
Judge agent: ed95268d-a095-4f70-9066-055bf6d286cd
Final scores: 4/4/3/4/4 = 3.8
Verdict: PASS
Largest discrepancy: Open the west shed's four bays (currently closed wall/door) and add louvered shutters and boxed cornice returns.
footprintProblem: none

36x43 ft main block, SW gable facade, asymmetrical door/door/window bays, three upper windows, gable window, full-front hip porch on four columns and flanking perpendicular sheds match photos and stated dimensions.
Side doubled/single windows, metal-gray roof, white clapboard and two brick chimneys are right; shutters, watertable/cornerboards and granite foundation are missing or only hinted.
East shed rolling door is a plain door panel and west open bays are closed, the largest feature discrepancy, but footprint including sheds is confident.
