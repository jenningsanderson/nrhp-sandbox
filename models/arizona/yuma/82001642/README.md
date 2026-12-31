---
nrhp_ref: '82001642'
name: Levy, Henry, House
state: arizona
county: yuma
city: Yuma
address: 602 2nd Ave.
gers_id: 1de9f8bf-d5ad-48af-aa0c-39e479406713
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62232603
lat: 32.71594375
eave_height_m: 3.4
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001642.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001642.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001642
sculpt: sculpt.py
anchor:
  lon: -114.62232603
  lat: 32.71594375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000075f574bfd4a75cc0f4972721a25b4040ff0cca8fd3a75cc000d01731a25b4040ff23d3a1d3a75cc0996ec8f5a55b4040abac12d1d4a75cc08d36d8e5a55b404075f574bfd4a75cc0f4972721a25b4040
  bbox:
  - -114.6223643
  - 32.7158853
  - -114.6222877
  - 32.7160022
publishable: false
footprint_problem: too-small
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

# 82001642 — Levy, Henry, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, front elevation from northeast)

1916 one-and-a-half-story frame Bungaloid, rectangular plan 53 ft deep x 28 ft wide, main roof gabled ridge parallel to street, single gabled dormer centred front roof plane, rectangular ventilators main gables, front porch full width recessed under roof on round/tapered columns on rectangular piers, stucco walls, shingled roof, broad roof/deep overhangs. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `1de9f8bf-d5ad-48af-aa0c-39e479406713` v4, score 35.4, dist 4.6 m,
area 86.2 m², sources Microsoft ML Buildings.
Score 35.4, dist 4.6 m, area 86.2 m2, footprint 7.2x12.9 m vs documented 16.2x8.5 m: proportions truncated/rotated, front fragment; 237 m2 merged candidate at 7.8 m rejected oversize. Modelled on chosen footprint with ridge parallel street. Identity held, footprint too-small. Margin vs next candidate score: 3.2.
Anchor = footprint ring vertex-mean (-114.62232603, 32.71594375), never the NRHP point
(-114.62223972799995, 32.71591115700005).

## Model / stages / palette / heights

1. Massing: modelled walls u -3.6..2.2 m (east), v -6.4..6.4 m (north) about the
   anchor, front east; stucco bungalow, ridge north-south parallel street, front dormer, full-width recessed porch east.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): remodelled to the documented 28 ft wide x 53 ft deep plan anchored at the front facade, full-width recessed porch on rectangular piers with round columns, centred front dormer and rectangular gable ventilators enlarged, detached unevidenced chimney removed. Placement beyond the truncated footprint is inference; identity remains held. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 3.4 m / total 5.9 m: 1.5 story bungalow roof from sheet/photo; Overture height 3.5 m below ridge.
Palette WALL [0.87, 0.82, 0.72, 1], ROOF [0.44, 0.39, 0.35, 1], ACCENT [0.27, 0.29, 0.31, 1], texture stucco,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001642 (independent, az2-2 Yuma)

Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Truncated footprint (7.2x12.9 m vs documented 28x53 ft) compresses depth, and the chimney floats detached above the roof in the render.
footprintProblem: too-small

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001642-Text.txt / img/82001642-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001642.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: Ridge parallel to street, centred front dormer and full-width recessed porch on piers are attempted and stucco palette fits, but porch columns/piers and rectangular gable ventilators are weak and openings twist. Detail/regression: floating chimney is a silhouette defect to remove or ground with evidence.

## Re-judge (stage-5, independent)

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Truncated footprint (7.2x12.9 m vs documented 28x53 ft) does not establish placement; remodelling to the documented plan anchored at the front facade is inference beyond the footprint.
footprintProblem: too-small

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001642-Text.txt / img/82001642-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: Ridge parallel to street, centred front dormer, full-width recessed porch on rectangular piers with round columns and stucco palette fit the sheet/photo. Rectangular gable ventilators are weak, roof plane is broken/triangulated, and openings bowtie.
Regression check: Detached unevidenced chimney removed (silhouette defect fixed); porch/dormer/ventilator enlargement is documented, panelization bowties regress opening regularity vs stage-3.
