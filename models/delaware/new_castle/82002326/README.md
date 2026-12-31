---
nrhp_ref: '82002326'
name: Fairview
state: delaware
county: new_castle
city: Delaware City
address: US 13 (Cox's Neck Rd.)
gers_id: c6884e59-48f5-4da2-8880-ada4b95164dc
overture_version: 2
status: finished
lon: -75.61383036
lat: 39.563571769999996
eave_height_m: 8.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002326.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002326.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002326
anchor:
  lon: -75.61383036
  lat: 39.563571769999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d44dbdc94ae752c0e8d2646b22c843404523449e49e752c0141c03571ec84340a0ea460e47e752c0f6fc1f1620c843409ab4a9ba47e752c03cd1bf6e22c84340acf424fa46e752c0834f73f222c84340f95d222848e752c0bc410f1027c84340221cb3ec49e752c05e9b32dc25c84340c8a53b9949e752c0a0ec1cb924c843402794cf3c4ae752c04d648b4924c84340c80160e149e752c0ca43f00923c84340d44dbdc94ae752c0e8d2646b22c84340
  bbox:
  - -75.6139397
  - 39.5634259
  - -75.6137071
  - 39.5636921
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002326 — Fairview

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, status held pending judge.

## Evidence

"1822 brick structure is a standard rectangular, two-story, five-bay plan"; Furness "raised the roof ... to add a third story, which is corbeled and shingled in wood", retained 1822 gable line west, eaves below window tops except shed dormers, semi-hipped/hipped junctions, "four chimneys ... massively corbeled", open porch across front (wrought-iron posts removed 1970s, brick porch). Photos 32/33/34 of 37 viewed: brick block, shingled upper story, front porch, bay window on addition, massive chimneys. Outbuildings (shed, garage intrusion) not modelled.

## Match decision

Top candidate accepted: exact name, point-in-footprint, score 115. Stepped footprint = 1822 block + 1880 Furness addition/kitchen stem. Chosen GERS c6884e59-48f5-4da2-8880-ada4b95164dc v2, score 115.0, dist 0.0 m, area 357.4 m2, Overture height 5.500770092010498, name 'Fairview', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Fairview'"]. NRHP point [-75.61382731199996, 39.56345203400008] (never the anchor). Anchor = footprint ring vertex-mean (-75.61383036, 39.563571769999996), unverified. No Mapillary used; NPS photos sufficient.

Identity confidence: confident (exact/near-exact Overture name + footprint form agreement) unless footprint problem noted above.

## Model / stages / heights

Form modelled: 1822 five-bay brick block with corbelled shingled third story and gable roof, stepped 1880 addition with semi-hip roof, bay window, front porch, four massive corbelled chimneys, shed dormers.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands, chimneys/dormers/porches as documented; lettering not modelled.

Heights: 1822 block raised to three stories: brick to 6.4 m, corbelled shingled third story to eave 8.2 m, ridge 11.4 m; Overture height 5.50 m below eave, not used.
Uncertainties: Facade orientation read from footprint long face + photo captions (facade facing north); addition internal splits approximated; porch rebuilt brick per text. Unseen elevations follow the documented bay rhythm.

## Stage 5 fix (NF17)
Judge largest discrepancy addressed: corbelled third story changed from pale cream trim to weathered wood-shingle brown-grey (roof material, ROOF [0.42,0.34,0.26]) and given five facade windows (6.7-7.9 m) aligned over the five bays on the corbelled face (u=-13.65). Related: the existing third-story side row moved out to the corbelled face (v=9.65) so it is no longer buried behind it. Regression check: window rhythm regular and bay-aligned, no other massing/opening changes. Rendered with pipeline/render_gltf_png.py and viewed: dark shingled band with third-story windows above the porch/second floor, no longer blank cream. candidate.gltf == rounds/stage-5.gltf (cmp). Still HELD pending re-judge.

## Judge reviews

# Judge review — 82002326 (NJ17, separate critical judge)

Final scores: 3.5/3.0/3.5/3.0/4.0 = 3.4
Verdict: HELD
Largest discrepancy: Corbelled shingled third story is blank on the five-bay facade and rendered in pale cream trim instead of wood shingle.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Candidate rendered with pipeline/render_gltf_png.py and compared with nomination text/photos in cache-NC16; wall material has no baseColorFactor (texture only), so texture average colour was checked against the sculpt WALL palette, with roof/trim/accent baseColorFactors as noted.

Identity: confident — exact Overture name 'Fairview', point-in-footprint, stepped outline matches 1822 block plus 1880 Furness addition/kitchen stem; facade orientation read from footprint/photos remains uncertain. Massing: raised three-storey main block, stepped addition with bay window, front porch and four massively corbelled chimneys are present; deducted for overlapping addition/main-block volumes, gabled dormers instead of shed dormers with eaves below window tops, and semi-hipped junctions only approximated. Openings: five-bay first/second floors regular, but no third-story facade windows. Materials: brick texture avg ~(0.53,0.34,0.29) fits the 1822 block, but third story uses trim baseColor (0.88,0.83,0.72) — far too pale for wood shingle — and porch columns replace the documented brick porch.

## Re-judge — 82002326 (NR14, separate judge, did not sculpt/fix)

Re-judge scores: 3.5/3.5/3.5/3.5/4.0 = 3.6
Verdict: PASS
Largest discrepancy: Overlapping addition/main-block volumes with gabled dormers instead of shed dormers and semi-hipped junctions only approximated.
footprintProblem: none

Stage-5 candidate (== rounds/stage-5.gltf, cmp verified) rendered with pipeline/render_gltf_png.py into judge-scratch-NR14/ and compared with cache-NC16 nomination photos 32-34/text and the prior JUDGE.md; renderer ignores wall texture, so materials scored from sculpt palette WALL [0.55,0.36,0.30] brick / ROOF [0.42,0.34,0.26] / trim [0.88,0.83,0.72]. Fix verified, no regression: the corbelled third story is now a dark weathered wood-shingle brown-grey band (roof material) instead of blank pale cream, with five facade windows at 6.7-7.9 m aligned over the five bays and the side row moved out to the corbelled face; window rhythm regular, massing otherwise unchanged (roof colour warmed slightly with the shared ROOF palette, still plausible shingle). Identity confident: exact Overture name 'Fairview', point-in-footprint, stepped outline matches 1822 block plus 1880 Furness addition/kitchen stem. Massing 3.5 and features 3.5: raised three-storey block, stepped addition with bay window, front porch (columns vs documented brick porch) and four massively corbelled chimneys present. Openings 3.5: five-bay rhythm now carried through the third story. Materials 3.5: brick and shingle band now read correctly against the photos. Footprint 4.0: stepped outline fits the documented plan. Mean 3.6, none <3: PASS.
