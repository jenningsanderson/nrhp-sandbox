---
nrhp_ref: '82001661'
name: Yuma County Courthouse
state: arizona
county: yuma
city: Yuma
address: 168 S. 2nd Ave.
gers_id: 3759d24c-13f6-40e7-9172-be4f69162b8b
overture_version: 2
status: finished
held_reason: null
lon: -114.62253667
lat: 32.7239403
eave_height_m: 8.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001661.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001661.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001661
sculpt: sculpt.py
anchor:
  lon: -114.62253667
  lat: 32.7239403
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000180000001bd5e940d6a75cc0712cde7eaf5c40405010864bd8a75cc0dc6c077eaf5c404085b01a4bd8a75cc0304388d0ad5c404086cabf96d7a75cc0304388d0ad5c404086cabf96d7a75cc0721ea919ad5c4040254685a0d9a75cc0dd5ed218ad5c40405be619a0d9a75cc03db5faeaaa5c4040bbf1eec8d8a75cc03db5faeaaa5c4040bbf1eec8d8a75cc056b549eaa95c40403161342bdba75cc0c1f572e9a95c40406601c92adba75cc0a54a94bda55c404014de2fb0d8a75cc03a0a6bbea55c40404a7ec4afd8a75cc03c44edc8a25c4040b0d63f3ed7a75cc03c44edc8a25c40405d0c2fd2d5a75cc0d003c4c9a25c4040276c9ad2d5a75cc07cf9f8dfa55c404045402a6ad5a75cc010b9cfe0a55c404010a0956ad5a75cc014f4cdeca95c40405df525c0d5a75cc014f4cdeca95c4040275591c0d5a75cc0a2a24511ad5c40404b28d8dad6a75cc00de36e10ad5c4040158843dbd6a75cc0d73f3ed7ad5c40401bd5e940d6a75cc06cff14d8ad5c40401bd5e940d6a75cc0712cde7eaf5c4040
  bbox:
  - -114.622752
  - 32.7237178
  - -114.6224008
  - 32.7241057
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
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

# 82001661 — Yuma County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge verdict HELD; see JUDGE.md).

## Evidence

Two-and-a-half-story eclectic courthouse, T-shaped plan 116ft wide x 102ft deep, front in three elements: taller slightly projecting frontispiece and two lower side wings, central mass three bays divided by colossal pilasters supporting entablature surmounted by five semicircular-topped windows, other frontispiece windows rectangular, arched entry, terrazzo walls with articulated joints and quoins. Photo: palm-lined front, arched upper windows. Nomination Text and Photos PDFs fetched to tranche cache-az2-3 and read/viewed (photo contact sheet). Mapillary not used.

## Match decision

Chosen GERS `3759d24c-13f6-40e7-9172-be4f69162b8b` v2, score 102.9, dist 0.0 m,
area 921.9 m², height 12.545600891113281, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name Yuma County Judicial Assistance Unit.
point-in-footprint with name similarity; footprint T-plan 33x43m matches documented size, modelled frontispiece plus side wings.
Anchor = footprint ring vertex-mean (-114.62253667, 32.72394030), never the NRHP point [-114.62245439099996, 32.72389573700008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.9×32.9 m frame (u at -90.0°, front E at +v);
   modelled main mass u -5.4..11.7, v -2.1..12.4 — openings placed on modelled
   walls, not the footprint bounding box, where the footprint is merged/oversize.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: bands/cornices, porch/arcade/loggia, chimneys, parapets as documented; lettering not modelled.
5. Stage-5 fix (judge largest discrepancy): Total modelled width scaled to documented 116 ft (35.36 m); wings raised and given three bays per floor, articulated joint bands, and alternating quoin blocks at frontispiece/wing corners.

Heights eave 8.2 m / total 11.0 m from nomination dimensions, story count and
photo proportion. Palette wall [0.84, 0.78, 0.68, 1], roof [0.55, 0.48, 0.42, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 82001661 Yuma County Courthouse

Independent judge (not sculptor). Evidence: nomination Text/Photos from cache-az2-3
(Section 7/inventory description + photo), README match decision, candidate.gltf
render via pipeline/render_gltf_png.py, sculpt.py inspected only to confirm
features on the far side of the fixed isometric render. No sculpt.py edits.
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: Side wings are too sparse/low and total modelled width (~41 m) exceeds documented 116 ft; quoins/articulated terrazzo joints absent
footprintProblem: complex

## Critique
T-plan point-in-footprint match is strong. Taller frontispiece with five semicircular-topped upper windows, arched entry, colossal pilasters, entablature and lower side wings are present in code, but render flattening and only two bays per wing weaken courthouse identity vs photo.

## Regression / detail check
Arched top row vs rectangular lower windows correct; pilaster/entablature silhouette present, no invented dome/spire.
Window/opening regularity checked against photo rhythm; silhouette details
(chimneys, dormers, signage, finials/statue-vs-spire) checked as noted above.

## Re-judge (stage-5, independent)

Final scores: 3/4/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: side wings remain low with flat roofs and terrazzo joint/Quoin detail is token at render scale
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Total width scaled to documented 116 ft, wings raised with three bays per floor, joint bands and alternating quoins added; taller frontispiece with five semicircular upper windows, arched entry, pilasters/entablature. T-plan point-in-footprint name match strong.

Regression/detail check: Vs stage-3: width/wing/quoin corrections; arched windows regular, no statue/spire confusion.
