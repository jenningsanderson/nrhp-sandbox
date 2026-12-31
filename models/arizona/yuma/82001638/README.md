---
nrhp_ref: '82001638'
name: Hodges, Peter B., House
state: arizona
county: yuma
city: Yuma
address: 209 Orange Ave.
gers_id: f9d3aedb-75b6-4eab-82f0-f69975a381a4
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62227671
lat: 32.71900281
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001638.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001638.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001638
sculpt: sculpt.py
anchor:
  lon: -114.62227671
  lat: 32.71900281
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000004791b586d2a75cc00cf9b1930b5c4040c453d9c1d2a75cc0839fddc60b5c40405ecaafd5d4a75cc0e99ed046095c40400be6f91dd4a75cc0853bbc8c075c4040760f1a0bd4a75cc0cc2f39a4075c4040a0072ddad2a75cc0c28defe6045c404065ef7b8ad2a75cc04b9f0c44055c40404791b586d2a75cc00cf9b1930b5c4040
  bbox:
  - -114.6223654
  - 32.7188996
  - -114.6222245
  - 32.7191094
publishable: false
footprint_problem: merged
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

# 82001638 — Hodges, Peter B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, front from northwest)

1905 one-story adobe Georgian Revival-influenced house, symmetrical, core 40 ft square, rectangular bay windows front and frame porch rear, main roof truncated hip, centre gables extend to front/side facades, circular ventilators floral cut-outs in gables, hipped roof band below eave covering window bays terminating at pedimented entry, stucco finished to resemble coursed masonry with quoins. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `f9d3aedb-75b6-4eab-82f0-f69975a381a4` v1, score 28.0, dist 12.0 m,
area 169.5 m², sources OpenStreetMap.
Nearest candidate 12.0 m, score 28.0, area 169.5 m2 but outline bent/merged spanning 23.2 m north-south; documented core 12.2 m square modelled on northern portion nearest NRHP point, southern tail not modelled. Same GERS is secondary candidate for neighbouring refs; assigned here as nearest. Identity held, merged. Margin vs next candidate score: 5.1.
Anchor = footprint ring vertex-mean (-114.62227671, 32.71900281), never the NRHP point
(-114.62219479899994, 32.71921137900006).

## Model / stages / palette / heights

1. Massing: modelled walls u -5.0..6.5 m (east), v 0.0..11.0 m (north) about the
   anchor, front east; square adobe core subset, truncated hip, centre gables with circular vents, bay windows, pedimented entry, quoins.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): centre gables rebuilt in the front/side facade planes each with a circular floral ventilator (not dormers), bay windows given openings, pedimented entry triangle added, alternating quoins at corners, unevidenced chimney removed. Merged-footprint subset remains held. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 3.6 m / total 6.0 m: One story + truncated hip/centre gables from sheet/photo; no Overture height.
Palette WALL [0.88, 0.84, 0.76, 1], ROOF [0.43, 0.39, 0.35, 1], ACCENT [0.27, 0.29, 0.31, 1], texture ashlar,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001638 (independent, az2-2 Yuma)

Scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: Bent/merged footprint spanning 23.2 m is subset-modelled, so the documented 40 ft square core placement/plan are unreliable.
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001638-Text.txt / img/82001638-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001638.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: Truncated hip is present but centre gables read as dormers, circular floral ventilators, rectangular bay windows, hipped band to pedimented entry and quoins/coursed-masonry stucco are weak/absent; chimney unevidenced. Detail check fails on circular vents and quoins.

## Re-judge (stage-5, independent)

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Bent/merged footprint spanning 23.2 m is subset-modelled, so the documented 40 ft square core placement/plan remain unreliable.
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001638-Text.txt / img/82001638-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: Truncated hip, centre gables in the facade planes with circular floral ventilators, bay windows, pedimented entry and alternating quoins now read in part. Hipped band below the eave to the entry and coursed-masonry stucco are weak, roof planes are fragmented, and openings bowtie.
Regression check: Unevidenced chimney removed; circular vents/quoins/pediment are documented detail, not ornament creep. Panelization triangulation regresses roof/wall cleanliness vs stage-3.
