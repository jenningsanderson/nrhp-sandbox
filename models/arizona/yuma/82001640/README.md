---
nrhp_ref: '82001640'
name: Jackson, E.B., House
state: arizona
county: yuma
city: Yuma
address: 572 1st Ave.
gers_id: 88fb10c1-0de9-4a15-a770-edf5a666d892
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62118921
lat: 32.71652634
eave_height_m: 3.3
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001640.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001640.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001640
sculpt: sculpt.py
anchor:
  lon: -114.62118921
  lat: 32.71652634
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000aa3b6068bfa75cc03ebe73deb55b40405d59fd6cbfa75cc0f5bd86e0b85b40408542041cc2a75cc066039fd5b85b40408542041cc2a75cc0019a52a8b85b4040a88b14cac2a75cc0425bcea5b85b40402b0e0cc5c2a75cc091d6732db55b40400897e9f2c1a75cc0e5d4ce30b55b40409d56c0f3c1a75cc0af038cd3b55b4040aa3b6068bfa75cc03ebe73deb55b4040
  bbox:
  - -114.621264
  - 32.7164666
  - -114.6210576
  - 32.7165795
publishable: false
footprint_problem: too-big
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

# 82001640 — Jackson, E.B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, front elevation (sheet))

1906 one-story rusticated concrete-block duplex, rectangular 30 ft wide x 60 ft deep, hipped roof asphalt shingles, exposed rafters, small cross-gabled dormers with ventilators north/south roof planes below ridge, recessed front porch wood posts, two entry doors each flanked by large rectangular window symmetrically in main facade, frame rear addition + apartment back of lot. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `88fb10c1-0de9-4a15-a770-edf5a666d892` v2, score 26.3, dist 13.7 m,
area 203.1 m², sources OpenStreetMap, Microsoft ML Buildings.
Near-tied candidates 13.6 m/132 m2 vs chosen 13.7 m/203 m2; chosen by dimension convergence: footprint 19.3x12.5 m vs documented 18.3x9.1 m + rear addition, nearer footprint only 12.6 m deep rejected on depth. Modelled walls subset to documented width. Identity held: near-tie reassignment. Margin vs next candidate score: -0.1.
Anchor = footprint ring vertex-mean (-114.62118921, 32.71652634), never the NRHP point
(-114.62092128199998, 32.71662270500008).

## Model / stages / palette / heights

1. Massing: modelled walls u -6.0..12.0 m (east), v -4.6..4.6 m (north) about the
   anchor, front east; rusticated block duplex subset, hip roof, cross-gable dormers N/S, recessed porch, twin doors.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): cross-gabled dormers enlarged with ventilators, side openings moved onto the modelled walls, exposed rafters extended, rear-addition window added, rusticated-block tone deepened, unevidenced chimney removed. Near-tied match remains held. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 3.3 m / total 5.4 m: One story + hip/dormers from sheet/photo; Overture height 5.0 m near total estimate.
Palette WALL [0.6, 0.53, 0.45, 1], ROOF [0.4, 0.37, 0.34, 1], ACCENT [0.27, 0.29, 0.31, 1], texture ashlar,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001640 (independent, az2-2 Yuma)

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Near-tied rival match chosen by dimensions; footprint depth/width exceed the documented 30x60 ft duplex, so identity/footprint remain held.
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001640-Text.txt / img/82001640-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001640.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: Hip roof, recessed porch and twin-door duplex idea are present, but cross-gabled dormers with ventilators on north/south planes are incomplete/offset, rusticated concrete block does not read, and openings twist. Detail: paired dormers and twin-door symmetry must be regular.

## Re-judge (stage-5, independent)

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Near-tied rival match chosen by dimensions; footprint depth/width exceed the documented 30x60 ft duplex, so identity/footprint remain held.
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001640-Text.txt / img/82001640-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: Hip roof, recessed front porch, twin-door duplex front and cross-gabled dormers with ventilators are present, exposed rafters extended and rusticated-block tone deepened. Dormers remain small/offset in reading, rusticated concrete block does not read as texture, and openings bowtie.
Regression check: Unevidenced chimney removed; dormer/rafter/rear-window additions are documented, no invented ornament. Panelization bowties regress window regularity vs stage-3.
