---
nrhp_ref: '82001643'
name: Marable, George, House
state: arizona
county: yuma
city: Yuma
address: 482 Orange Ave.
gers_id: e94119d2-884c-4195-b273-75b6cd5e1f5b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62254721
lat: 32.71931403
eave_height_m: 3.5
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001643.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001643.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001643
sculpt: sculpt.py
anchor:
  lon: -114.62254721
  lat: 32.71931403
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000002c51ac09d8a75cc08e9257e7185c4040131d1373daa75cc01d1f2dce185c40406c37667edaa75cc0b82231410d5c404025e7c41edaa75cc02982ee810c5c40402b4b7496d9a75cc0714859750c5c404017974ffbd2a75cc0856c0f31145c4040a6513706d3a75cc0e3e4d940155c40402c51ac09d8a75cc08e9257e7185c4040
  bbox:
  - -114.6227108
  - 32.7191302
  - -114.6222523
  - 32.71951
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

# 82001643 — Marable, George, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, front elevation from east)

1906 one-story frame Georgian Revival-influenced house, symmetrical massing irregular plan about 35 ft wide x 50 ft deep, main roof hipped centre gable front and side facades, round-headed ventilator keystone detailing each gable, wide clapboard walls, double-hung windows, central main entry, window bays flank entry, porch turned columns ties elevation together. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `e94119d2-884c-4195-b273-75b6cd5e1f5b` v4, score 90.0, dist 0.0 m,
area 1119.8 m², sources OpenStreetMap, Microsoft ML Buildings.
Point-in-footprint score 90.0 but footprint 1119.8 m2 (42.9x42.0 m) is merged complex also nearest candidate for Removed Fredley Apartments/House (82001634/35, not sculpted); house subset modelled near NRHP point at east side, rest not modelled. Duplicate GERS flagged. Identity held: merged. Margin vs next candidate score: 87.2.
Anchor = footprint ring vertex-mean (-114.62254721, 32.71931403), never the NRHP point
(-114.62235962599999, 32.719430267000064).

## Model / stages / palette / heights

1. Massing: modelled walls u 11.0..24.0 m (east), v 7.0..17.0 m (north) about the
   anchor, front east; clapboard subset block, hip roof, centre front/side gables, turned-column porch east, window bays.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): centre gables rebuilt in the front/side facade planes with round-headed keystone ventilators (not dormers), depth extended toward the documented 50 ft, side/rear openings on the modelled walls, unevidenced chimney removed. Merged duplicate-GERS subset remains held. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 3.5 m / total 5.8 m: One story + hip/centre gables from sheet/photo; Overture height 3.8 m is merged-complex value.
Palette WALL [0.88, 0.84, 0.76, 1], ROOF [0.43, 0.39, 0.35, 1], ACCENT [0.27, 0.29, 0.31, 1], texture clapboard,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001643 (independent, az2-2 Yuma)

Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Merged duplicate-GERS 1119.8 m2 complex footprint; house subset near NRHP point does not establish plan/placement for the 35x50 ft house.
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001643-Text.txt / img/82001643-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001643.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: Hip roof, porch with columns and window-bay idea are present and clapboard palette fits, but centre front/side gables read as dormers, round-headed ventilators with keystone detailing are absent, openings twist, and chimney is unevidenced. Detail check fails on round vent/keystone silhouette.

## Re-judge (stage-5, independent)

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Merged duplicate-GERS 1119.8 m2 complex footprint; house subset near the NRHP point does not establish plan/placement for the 35x50 ft house.
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001643-Text.txt / img/82001643-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: Hip roof, centre gables in the facade planes with round-headed ventilators, porch with columns, window bays flanking the central entry and clapboard palette are present, depth extended toward 50 ft. Keystone detailing does not read, gables remain small triangles, and openings bowtie.
Regression check: Unevidenced chimney removed; centre-gable/ventilator rebuild is documented identity, not dormer creep. Panelization triangulation regresses facade cleanliness vs stage-3.
