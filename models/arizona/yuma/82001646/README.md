---
nrhp_ref: '82001646'
name: Methodist Parsonage
state: arizona
county: yuma
city: Yuma
address: 248 S. 1st Ave.
gers_id: feeabcab-db62-4fda-b391-603720411a7f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62109711
lat: 32.72251076
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001646.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001646.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001646
sculpt: sculpt.py
anchor:
  lon: -114.62109711
  lat: 32.72251076
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d4788e6dbea75cc092037635795c404010351b75bea75cc00d41c4bc7d5c4040af82ce5ac0a75cc043ca4faa7d5c40403205c655c0a75cc0ea8486b47c5c4040cdddf824c1a75cc0e451859a7c5c40403e23111ac1a75cc0bcb0355b795c40402ce9cd4dc0a75cc08c2c9963795c4040b587bd50c0a75cc03f051b32795c4040d4788e6dbea75cc092037635795c4040
  bbox:
  - -114.6211636
  - 32.7224486
  - -114.6209978
  - 32.7225872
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

# 82001646 — Methodist Parsonage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, front elevation from east)

1893/1898 one-story adobe parsonage, main body 26 ft wide x 30 ft deep, frame rear addition about 10x30 ft, plastered walls, truncated hip roof dormers gabled east face and shed south face, symmetrical front entry flanked casement windows, discrete openings, porch and roofing replaced 1938 remodel. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `feeabcab-db62-4fda-b391-603720411a7f` v2, score 90.0, dist 0.0 m,
area 214.2 m², sources OpenStreetMap, Microsoft ML Buildings.
Point-in-footprint score 90.0, area 214.2 m2, footprint 15.5x15.3 m vs documented main+addition about 102 m2: oversize/merged, main block subset modelled with rear addition. Identity probable. Margin vs next candidate score: 63.4.
Anchor = footprint ring vertex-mean (-114.62109711, 32.72251076), never the NRHP point
(-114.621102985, 32.722562537000044).

## Model / stages / palette / heights

1. Massing: modelled walls u -4.0..7.0 m (east), v -5.0..5.5 m (north) about the
   anchor, front east; adobe main block subset, truncated hip, east gable + south shed dormers, symmetrical front, rear frame addition.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): east gabled dormer and true shed-roof south dormer modelled distinctly, replacement porch given four columns, side/rear openings moved onto the modelled main-block/addition walls, unevidenced chimney removed. Merged-footprint subset remains held. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 3.4 m / total 5.6 m: One story + truncated hip/dormers from sheet/photo; Overture height 5.7 m near total.
Palette WALL [0.89, 0.85, 0.77, 1], ROOF [0.43, 0.39, 0.35, 1], ACCENT [0.27, 0.29, 0.31, 1], texture stucco,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001646 (independent, az2-2 Yuma)

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Oversize/merged 214.2 m2 footprint versus documented main body 26x30 ft plus rear addition; subset placement remains held.
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001646-Text.txt / img/82001646-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001646.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: Truncated hip with east gable and south shed dormers is attempted and plaster palette fits, but dormers read as generic gable dormers, symmetrical entry flanked by casements and replaced porch are weak/single-column, openings twist, and chimney is unevidenced. Detail: dormer types must differ east vs south.

## Re-judge (stage-5, independent)

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Oversize/merged 214.2 m2 footprint versus documented main body 26x30 ft plus rear addition; subset placement remains held.
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001646-Text.txt / img/82001646-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: Truncated hip with distinct east gabled dormer and south shed dormer, replacement porch with four columns, symmetrical entry flanked by casements and plaster palette fit the sheet/photo. Dormers remain small, porch/entry detail is weak in this view, and openings bowtie.
Regression check: Unevidenced chimney removed; distinct dormer types/four-column porch are documented corrections, no ornament creep. Panelization bowties regress opening regularity vs stage-3.
