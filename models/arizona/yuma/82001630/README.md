---
nrhp_ref: '82001630'
name: Dressing Apartments
state: arizona
county: yuma
city: Yuma
address: 146 1st Ave.
gers_id: 6cc87c6f-bee3-402b-866b-eeef0152c7a8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62109763
lat: 32.7244157
eave_height_m: 2.9
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001630.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001630.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001630
sculpt: sculpt.py
anchor:
  lon: -114.62109763
  lat: 32.7244157
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007bd168bcbea75cc0122d1e83ba5c4040917d9065c1a75cc06b30687cba5c4040325e4e64c1a75cc06c088ecbb85c40405152bbbabea75cc0130544d2b85c40407bd168bcbea75cc0122d1e83ba5c4040
  bbox:
  - -114.621179
  - 32.7243895
  - -114.6210162
  - 32.7244419
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001630 — Dressing Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, east facades)

1915-17 Dressing Apartments: six separate one-story frame/stucco buildings, rectangular plan average 40x15 ft, symmetrical massing, gabled roofs wood/asphalt shingles, triangular ventilators at gable heads, exposed rafters at overhangs, entry offset in recessed front wall plane flanked by window, recessed porch defined by three columns under gable end, flat trim. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `6cc87c6f-bee3-402b-866b-eeef0152c7a8` v2, score 38.5, dist 1.5 m,
area 86.8 m², sources OpenStreetMap, Microsoft ML Buildings.
Score 38.5, dist 1.5 m, area 86.8 m2, footprint 15.2x5.8 m vs documented unit 12.2x4.6 m; complex of six identical units, nearest unit modelled only, other five not modelled. Identity probable for modelled unit, complex flagged. Margin vs next candidate score: 2.6.
Anchor = footprint ring vertex-mean (-114.62109763, 32.72441570), never the NRHP point
(-114.62100057299995, 32.724409182000045).

## Model / stages / palette / heights

1. Massing: modelled walls u -7.6..7.6 m (east), v -2.9..2.9 m (north) about the
   anchor, front east; single gable-end unit, recessed entry porch with three columns east, triangular gable vent.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): triangular gable ventilator modelled as a triangle (was rectangle), recessed porch given a ceiling plane and entry sidelight, exposed rafters on the modelled side walls, unevidenced chimney removed. Only the nearest of six units is modelled; complex remains held. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 2.9 m / total 4.6 m: One story + gable from sheet/photo; Overture height 3.4 m below ridge, not used for total.
Palette WALL [0.87, 0.82, 0.73, 1], ROOF [0.43, 0.38, 0.34, 1], ACCENT [0.27, 0.29, 0.31, 1], texture stucco,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001630 (independent, az2-2 Yuma)

Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Only one of six Dressing Apartment buildings is modelled, and that unit's footprint (15.2x5.8 m) is oversize versus the documented average 40x15 ft unit.
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001630-Text.txt / img/82001630-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001630.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: Gable-end form and three-column porch idea are present, but porch is not clearly recessed, triangular gable ventilator/exposed rafters are weak, openings twist, and chimney is unevidenced. Stucco palette plausible. Detail: triangular vent and recessed entry plane need explicit modelling.

## Re-judge (stage-5, independent)

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Only one of six Dressing Apartment buildings is modelled and that unit's footprint (15.2x5.8 m) is oversize versus the documented average 40x15 ft unit.
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001630-Text.txt / img/82001630-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: Gable-end form, triangular gable ventilator (now triangular), recessed porch with entry and stucco palette read against the photo of the row. Exposed rafters are tiny, porch recess/three columns are weak in this view, and side openings are bowties.
Regression check: Unevidenced chimney removed; triangular vent/recessed-porch ceiling are evidence-based corrections, panelization triangulation regresses wall/opening cleanliness vs stage-3.
