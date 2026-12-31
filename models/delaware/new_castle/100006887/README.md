---
nrhp_ref: '100006887'
name: African Union Church and Cemetery of Iron Hill
state: delaware
county: new_castle
city: Newark
address: 1578 Whittaker Rd.
gers_id: 9c2e7cb6-d998-4d02-9b9a-5728c42ec480
overture_version: 2
status: finished
lon: -75.76194065
lat: 39.633022475
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006887.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006887.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006887
anchor:
  lon: -75.76194065
  lat: 39.633022475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000917af42bc2f052c01f14ef5b08d143407d48ae51c5f052c0e47107a007d1434089247a19c5f052c0214e716605d143409d56c0f3c1f052c0f1af2f2306d14340917af42bc2f052c01f14ef5b08d14340
  bbox:
  - -75.7620434
  - 39.6329773
  - -75.7618379
  - 39.6330676
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.0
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

# 100006887 — African Union Church and Cemetery of Iron Hill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate (geometry identical;
2-byte slug difference), pending judge. Status held pending independent judge.

## Evidence

NPS Text/Photos PDFs are placeholder PNGs; Delaware SHPO nomination form read (http://history.delaware.gov/wp-content/uploads/sites/179/2021/02/African-Union-Church-and-Cemetery-of-Iron-Hill_National-Register-Nomination-form.pdf), Section 7 + photo log (photos not embedded). Quoted: "one-and-a-half story, three-bay, frame building clad in asbestos shingles, painted brick red"; "two early-twentieth century frame additions, including a vestibule at the front and a choir box at the rear"; side windows with "fixed triangular wood windows above"; vestibule "pair of plain metal doors painted red"; choir box "sheltered by a hipped roof". Social hall + cemetery are contributing but separate resources, not modelled. No Mapillary used.

## Match decision

Top candidate chosen (score 90 >= 34): GERS 9c2e7cb6-d998-4d02-9b9a-5728c42ec480 v2,
dist 0.0 m, area 127.7 m2, Overture height 4.933542251586914, floors None,
name 'St. Daniels UME Church', evidence ['point-in-footprint', 'dist 0.0m']. Identity confidence: confident — point-in-footprint, Overture name = current name St. Daniel's.
NRHP point [-75.76189999999997, 39.633020000000045] (never the anchor). Anchor = footprint ring
vertex-mean (-75.76194065, 39.633022475), unverified.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos/log.
3. Materials/refinement: palette/texture, trim, signature features.

Form modelled: Red frame main block front-gable, shallower front vestibule with paired doors/white cross, hipped rear choir box, three side windows with triangular lights each side, gable window, boarded choir windows, S choir door.
Heights: eave 3.6 m, total 6.4 m (see sculpt.py height note).
Render checked with pipeline/render_gltf_png.py; obvious errors fixed
(Parker glass-front/sign cone, St. Nicholas porch steps). Isometric renderer
triangulation shading artifacts remain on large wall planes.

## Uncertainties / footprint problems

Clean rectangle 16.7x7.6 m fits church+additions; no footprint problem beyond anchor unverified.
No embedded photos viewed (log only); heights from 1.5-story proportions; wall red renders pale in isometric renderer (texture ignored).

## Judge reviews

# Judge review — 100006887 African Union Church and Cemetery of Iron Hill (NJ3, separate critical judge, did not sculpt)

Final scores: 4.0/3.5/3.0/3.0/4.0 = 3.6
Verdict: PASS
Largest discrepancy: The white cross is mounted on the main gable wall behind/above the vestibule roof where it is barely visible, while Section 7 places it on the side of the building.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity confidence: confident — point-in-footprint at 1578 Whittaker Rd., Overture name "St. Daniels UME Church" is the current name in the nomination; social hall/cemetery are separate contributing resources, correctly not modelled.

Justification: Delaware SHPO nomination Section 7 + photo log checked in cache-NC3 (NPS Text/Photos PDFs are placeholders, no embedded photos); candidate rendered to judge-scratch-NJ3/100006887.png and viewed. Massing 4.0: 1.5-story front-gable main block, shallower front-gable vestibule spanning the front, hipped rear choir box — proportions and hierarchy correct. Openings 3.5: three large side windows each side with triangular lights above, paired front doors, gable window, boarded choir windows and S choir door all present and regular; triangular lights render as plain white rectangles, not triangles. Features 3.0: corner boards, eave trim bands and front step present; cross misplaced/hidden, no sign, floodlights or date stone. Materials 3.0: brick-red wall palette and red doors are correct in spec (renderer ignores wall texture), but clapboard texture stands in for asbestos shingles and the white-covered foundation slab is wrong for the main block's rubble fieldstone foundation and oversized. Footprint 4.0: clean 16.7 x 7.6 m rectangle fits church plus both additions.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
