---
nrhp_ref: '82001629'
name: Connor House
state: arizona
county: yuma
city: Yuma
address: 281 S. 1st Ave.
gers_id: 36fba6c9-0aaf-4388-aec2-0b4afd3ccd95
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62116957
lat: 32.72176972
eave_height_m: 3.2
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001629.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001629.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001629
sculpt: sculpt.py
anchor:
  lon: -114.62116957
  lat: 32.72176972
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d358b1aec0a75cc0f832f6ca615c40402a36e675c4a75cc039f471c8615c404096760f75c4a75cc02939cc3c5e5c4040c885b993bea75cc07c3727405e5c404087c43d96bea75cc00c7151d2685c4040fdd75eb0c0a75cc0e2f1a3d0685c4040d358b1aec0a75cc0f832f6ca615c4040
  bbox:
  - -114.621366
  - 32.7216259
  - -114.6210069
  - 32.7219489
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001629 — Connor House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, front from west (sheet) / front elevation)

1896 one-story adobe house 25 ft wide x 55 ft deep, wood-frame front porch and rear additions, gabled roof composition shingles, plastered painted walls, discrete doors/windows, louvered ventilators upper gables, plain detailing, symmetrical front with two doorways into side-by-side rooms. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `36fba6c9-0aaf-4388-aec2-0b4afd3ccd95` v2, score 90.0, dist 0.0 m,
area 686.8 m², sources OpenStreetMap, Microsoft ML Buildings.
Point-in-footprint score 90.0 but footprint 686.8 m2 (33.6x35.7 m, named Democratic Party of Yuma) is a merged complex vs documented 128 m2 house; house subset modelled at east strip near NRHP point, rest of merged footprint not modelled. Identity held: merged. Margin vs next candidate score: 66.7.
Anchor = footprint ring vertex-mean (-114.62116957, 32.72176972), never the NRHP point
(-114.62101432299994, 32.72188453900003).

## Model / stages / palette / heights

1. Massing: modelled walls u 3.5..15.0 m (east), v 8.5..16.2 m (north) about the
   anchor, front east; adobe gable block subset, frame front porch east, twin front doors, louvered gable vents.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): documented rear addition modelled westward, louver slats added to the gable ventilator, unevidenced chimney removed; plain detailing kept. Merged-complex subset placement remains held. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 3.2 m / total 5.2 m: One story + gable from sheet/photo; Overture height 5.8 m is merged-complex value, not used.
Palette WALL [0.89, 0.85, 0.77, 1], ROOF [0.4, 0.37, 0.34, 1], ACCENT [0.26, 0.28, 0.3, 1], texture stucco,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001629 (independent, az2-2 Yuma)

Scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: House is a subset placed at the edge of a merged 686.8 m2 complex footprint versus the documented 25x55 ft adobe house, so footprint fit/placement are unreliable.
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001629-Text.txt / img/82001629-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001629.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: Gabled adobe block, frame porch and twin-door idea are present and plaster palette fits, but porch roof geometry is distorted, louvered gable vent reads as a bowtie, and chimney is unevidenced. Detail: plain detailing is correct; do not add ornament, fix vent/opening regularity.

## Re-judge (stage-5, independent)

Final scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: House remains a subset at the edge of a merged 686.8 m2 complex footprint versus the documented 25x55 ft adobe house, so footprint fit/placement are unreliable.
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001629-Text.txt / img/82001629-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: Gabled adobe block, frame front porch, twin-door front and plaster palette fit the sheet/photo, rear addition now modelled and plain detailing correctly kept. Louvered gable ventilator still reads as a small bowtie and several openings twist.
Regression check: Unevidenced chimney removed and louver slats are documented detail, no invented ornament; panelization bowties are a render regression vs stage-3's cleaner walls.
