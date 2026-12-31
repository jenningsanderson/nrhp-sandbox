---
nrhp_ref: '82001637'
name: Griffin, Alfred, House
state: arizona
county: yuma
city: Yuma
address: 641 1st Ave.
gers_id: a257e438-6e88-456d-84a2-c15119e8b9fb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62057435
lat: 32.71526037
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001637.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001637.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001637
sculpt: sculpt.py
anchor:
  lon: -114.62057435
  lat: 32.71526037
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000009dddb5dfb5a75cc087c3d2c08f5b4040d776c9eeb8a75cc0637726d98f5b4040725298f7b8a75cc08ed4319d8c5b40409ba333d5b8a75cc0fa145b9c8c5b404090824cd7b8a75cc00667f0f78b5b40409146054eb6a75cc0a730a5e48b5b4040ea494f47b6a75cc028c1d1448e5b4040859be7e3b5a75cc06a824d428e5b40409dddb5dfb5a75cc087c3d2c08f5b4040
  bbox:
  - -114.6206645
  - 32.7152067
  - -114.6204757
  - 32.7153274
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001637 — Griffin, Alfred, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, front elevation from west)

1908 one-story brick cottage, masonry core 25 ft deep x 30 ft wide, frame additions south and east, symmetrical front single double-hung windows either side paneled door with sidelights, segmental arches over brick openings, pyramidal roof moderate pitch, chimney protrudes from apex, triangular ventilator dormers, front porch removed. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `a257e438-6e88-456d-84a2-c15119e8b9fb` v2, score 90.0, dist 0.0 m,
area 209.1 m², sources OpenStreetMap, Microsoft ML Buildings.
Point-in-footprint score 90.0, area 209.1 m2, footprint 17.7x13.3 m vs core 7.6x9.1 m plus south/east additions: oversize incl. additions, modelled as core+additions block. Rival 167 m2 at 4.4 m rejected, point-in wins. Identity probable. Margin vs next candidate score: 54.4.
Anchor = footprint ring vertex-mean (-114.62057435, 32.71526037), never the NRHP point
(-114.62060274299995, 32.715293934000044).

## Model / stages / palette / heights

1. Massing: modelled walls u -8.0..9.0 m (east), v -5.8..7.2 m (north) about the
   anchor, front west; brick block, pyramidal roof, apex chimney, triangular vent dormers, segmental-arch openings.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): documented 25x30 ft masonry core remodelled separately from frame south/east additions, pyramidal roof over the core only with the documented apex chimney at the apex, triangular ventilator dormers, symmetrical front with sidelights and segmental arches on the modelled core wall, brick colour deepened. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 3.4 m / total 6.2 m: One story + pyramidal roof/chimney apex from sheet/photo; Overture height 4.1 m below ridge.
Palette WALL [0.52, 0.28, 0.2, 1], ROOF [0.42, 0.38, 0.35, 1], ACCENT [0.25, 0.27, 0.29, 1], texture brick,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001637 (independent, az2-2 Yuma)

Scores: 3/2/2/3/2 = 2.4
Verdict: HELD
Largest discrepancy: Oversize footprint including south/east additions is modelled as one broad block, diluting the 25x30 ft masonry core and its symmetrical front.
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001637-Text.txt / img/82001637-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001637.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: Pyramidal roof and triangular ventilator dormers are attempted, but roof is overly broad/low, apex chimney is tiny/offset in reading, paneled door with sidelights and segmental-arch openings are not legible, and brick renders washed tan. Detail: apex chimney must sit at apex; segmental arches need regularity.

## Re-judge (stage-5, independent)

Final scores: 3/2/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Oversize footprint including south/east frame additions still dilutes the 25x30 ft masonry core; additions render in the same brick-red as the core.
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001637-Text.txt / img/82001637-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: Pyramidal roof over the core only, apex chimney at the apex, triangular ventilator dormers and core/additions separation improve the massing against the sheet/photo. Symmetrical front with paneled door/sidelights and segmental-arch openings is not legible in this view, dormers spike like finials, and openings bowtie.
Regression check: Apex chimney is documented (correctly retained/placed, unlike unevidenced chimneys elsewhere); no front porch restored (documented removed). Panelization bowties regress opening regularity vs stage-3.
