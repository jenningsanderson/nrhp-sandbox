---
nrhp_ref: '98000645'
name: First Baptist Church
state: arkansas
county: chicot
city: Eudora
address: AR 159 S, 1 mi. S of Eudora
gers_id: ea85657a-cc31-49b6-9942-9b921335dfed
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity held: reassigned by exact name 134m from point'
lon: -91.27039812
lat: 33.09065258
eave_height_m: 4.3
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000645.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000645.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000645
sculpt: sculpt.py
anchor:
  lon: -91.27039812
  lat: 33.09065258
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000314a86d24dd156c05aa20e86958b4040af57fdb64cd156c0bbb9f8db9e8b404013e923954ed156c031ea5a7b9f8b4040603b18b14fd156c066924726968b4040314a86d24dd156c05aa20e86958b4040
  bbox:
  - -91.270489
  - 33.0905006
  - -91.2703073
  - 33.0908045
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity held: reassigned by exact name 134m from
    point'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000645 — First Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Nomination Text PDF read (Section 7); Photos PDF is a placeholder / not
separately digitized, so no photo claims are made beyond the text description.
First Baptist Church rebuilt 1946 (orig. 1900), white-painted wood-frame on brick/concrete piers, composition-shingled cross-gable roof with short gable-roof bell tower, solitary interior brick chimney near southwest corner, north front entrance vestibule with end gable below main roof, centered double-leaf doors with concrete steps flanked by two small 3/1 windows, rectangular louvered vent on bell tower above vestibule ridge, west elevation 3/1 vestibule + 1/1 nave + two 1/1 cross-gable + door into hipped-roof rear section, south rear 1/1 windows (single, triple group, single).

## Match decision

REASSIGNED by exact name: chosen named 'First Baptist Church' footprint 348.2m2, 10.8x32.1m, 134.3m from NRHP point (score 25.0 name-sim 1.00); nearest candidate (224.8m2, 26.6m, unnamed) explicitly rejected. identity_held for point offset, name convergence strong.
Chosen GERS `ea85657a-cc31-49b6-9942-9b921335dfed` v2, candidate score 25.0,
dist 134.3 m from its source record point, area 348.2 m²,
sources OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-91.27039812, 33.09065258), never the NRHP point [-91.26902763699997, 33.090070757000035].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 10.8×32 m
   on footprint axes (u at -11.3°, front at +v), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7.
3. Refinement: bands/cornices, chimneys, porch/tower/sign bands as documented;
   lettering not modelled.

Heights eave 4.3 m / total 7.2 m from nomination form and
story count. Wall [0.88, 0.87, 0.82, 1], roof [0.36, 0.34, 0.32, 1], accent [0.32, 0.36, 0.34, 1],
texture clapboard. Gaps/inference are flagged in held_reason, the match
decision and the evidence paragraph; unseen elevations follow the documented
rhythm. Mapillary not used except where noted in evidence.

## Judge reviews

# Judge review — 98000645 (Chicot County, Arkansas)

Independent judge (separate agent, not the sculptor), tranche ar-chicot-judge.
Evidence: nomination Section 7 from sculptor cache `cache-chicot/98000645-Text.txt`
(Photos PDF is a placeholder/not separately digitized),
README/sculpt.py evidence summary, and render of `candidate.gltf`
(`pipeline/render_gltf_png.py`). Note: the render shows wall material as a
default tan because the wall colour is carried by texture, so materials are
scored from the documented palette/texture, not the render tint.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: the 32 m footprint stretches the nave so the cross-gable section, vestibule and hipped rear section are spaced along an elongated plan that reads too long for the documented compact church
footprintProblem: complex

## Critique

White weatherboard church with cross-gable roof, short gable-roof bell tower with louvered vent, north entrance vestibule with double doors, concrete steps and flanking small windows, solitary brick chimney and hipped rear section are all present. Side fenestration is generic rather than the documented vestibule/nave/cross-gable sequence, cross-gable side entries and exposed rafter tails are missing, and tower height exceeds the stated total height. Exact-name footprint chosen despite the NRHP-point offset; cross/vestibule extend beyond the outline.

## Regression / detail check

Window regularity: regular but generic. Silhouette: bell tower correct in kind (not a spire), chimney present, no invented signage/dormer.
