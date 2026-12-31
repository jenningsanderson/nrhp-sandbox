---
nrhp_ref: '83001392'
name: John Evans House
state: delaware
county: new_castle
city: Newark
address: W. Main St. and N. College Ave.
gers_id: 96198ec9-3080-4a93-aa86-598950f0bf2f
overture_version: 2
status: finished
lon: -75.75430712857143
lat: 39.68321810714286
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001392.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001392.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001392
anchor:
  lon: -75.75430712857143
  lat: 39.68321810714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000053d8a2947f052c0d0b7054b75d743406428829348f052c0cab2165575d74340b10ae58e48f052c006ff113c74d74340f98b344c48f052c0dc7f643a74d74340db2d6e4848f052c0326255736fd74340cb2dad8644f052c0fdd8c9856fd743401827199444f052c060c0dc3873d74340481ee3e544f052c072fdbb3e73d74340a73d25e744f052c0b242363575d74340ee00f4a045f052c01d835f3475d7434059411da045f052c0bf805eb873d743408e7f55e446f052c0544035b973d7434071218fe046f052c0474ac4a574d743401d7f582547f052c01ecb16a474d74340053d8a2947f052c0d0b7054b75d74340
  bbox:
  - -75.7544297
  - 39.6830887
  - -75.7541825
  - 39.6832682
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001392 — John Evans House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text D: 'two-story, gable-roofed, brick building that measures six bays across its main (south) facade. A two-story wing, slightly lower in level than the main block, extends from eastern side of the rear (north) elevation'; 'two storefront bay windows installed on the south elevation' 1912; 'pedimented door frames on the south and east elevations'; 'Windows are six-over-nine sash with paneled shutters on the first floor and louvered shutters on the second. The gable dormers are lit by round-arched sash windows.' Photos: gambrel-profile roof, 3 south dormers, shutters, east facade + rear wing. Also known as Raub Hall (Univ. of Delaware) — web check confirms identity.

## Match decision

Top candidate chosen despite name 'Raub Hall' (the house's University of Delaware name): score 37.9, dist 2.1 m, area 340.5 m2, NW corner Main/College. 'George Evans House' candidate (48.8 m) rejected — different house. Footprint: main u-9..10.6 v-14.2..-1.6, NE rear wing u4.9..8.7 v-1.6..5.1, plus NW block u-10.4..-3 v1.8..5.5 + connector not in 1983 text (merged/later addition, modelled lower, flagged).
Identity confidence: confident (Raub Hall = John Evans House; corner location + form). Chosen GERS 96198ec9-3080-4a93-aa86-598950f0bf2f v2,
score 37.9, dist 2.1 m, area 340.5 m2,
Overture height 3.2422099113464355, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Raub Hall",
evidence ['dist 2.1m']. NRHP point [-75.75422043399993, 39.683282983000026] (never the anchor).
Anchor = footprint ring vertex-mean (-75.75430712857143, 39.68321810714286), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/buttresses/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.2 m, total 9.6 m. Main eave 6.2/gambrel ridge 9.6 m (2-story + dormers, Photos pp.1-2); rear wing lower.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 fix (HELD, judge NJ24)
Undocumented merged NW block/connector reduced to a low subordinate volume
(NW eave 3.5 m, shed roof to 4.0 m, ground-floor windows only; connector
3.0 m flat) so the documented six-bay main block (eave 6.2/ridge 9.6 m) and
lower NE rear wing dominate. Related: east pedimented door moved between
east window bays (no overlap), simplified trim lintels added over south/east
doors, and ground-floor windows/shutters behind the two 1912 storefront
bays removed. Candidate re-run no-args, copied to `rounds/stage-5.gltf`
(cmp identical), rendered and viewed from both azimuths: NW volume now reads
as a low shed behind the house, main six-bay block dominant, no new
complexity. JUDGE.md/index untouched; verdict remains HELD pending re-judge.

## Judge reviews

# Judge review — 83001392 John Evans House (NJ24, separate critical judge, did not sculpt)

Final scores: 3.5/3.0/3.5/3.5/3.0 = 3.3
Verdict: HELD
Largest discrepancy: The merged footprint's undocumented NW block and connector are modelled as a second tall gabled volume behind the house, diluting the documented six-bay main block plus lower NE rear wing.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity confidence: confident — footprint named "Raub Hall", the University of Delaware name for the John Evans House, at the NW corner of W. Main St. and N. College Ave.; "George Evans House" candidate correctly rejected.

Justification: Cached nomination text and Photos 47-48 in cache-NC23 checked; candidate rendered to judge-scratch-NJ24/render-83001392.png and viewed. Massing 3.5: two-story main block, gambrel-profile roof as photographed (text says gable-roofed) and lower rear wing are present, but the NW merged block reads as a competing house volume. Openings 3.0: regular six-bay south facade with shutters and three dormers (photos suggest a fourth), yet the east pedimented door overlaps the middle east window bay, and the two 1912 storefront bays cover ground-floor windows not shown that way in 1980. Features 3.5: storefront bays, eave band and chimneys present; pedimented door frames are not actually modelled as pediments. Materials 3.5: red-brick palette/texture, dark roof and dark shutters are correct (renderer shows wall texture as beige; palette judged from sculpt.py). Footprint 3.0: outline is the right building but merges the later NW block/connector with the historic house and rear wing, so the historic split is inferred.

## Re-judge NR19 (separate judge, did not sculpt/fix; stage-5)

Re-judge scores: 4.0/3.5/3.5/3.5/3.0 = 3.5
Verdict: PASS
Largest discrepancy: Only three south dormers are modelled versus four round-arched dormers in nomination Photo 47, and the documented pedimented south/east door frames remain flat lintels rather than pediments.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Identity confidence: confident — footprint named "Raub Hall", the University of Delaware name for the John Evans House, at W. Main St. and N. College Ave.; the separate George Evans House candidate was correctly rejected. Candidate (= rounds/stage-5.gltf, cmp-identical) rendered to judge-scratch-NR19/render-83001392.png and compared with cache-NC23 nomination text/Photos 47-48 and the stage-3 render. Regression check: stage 5 is a clear improvement with no new irregularity — the undocumented merged NW block/connector is now a low shed-roofed subordinate volume instead of a competing tall gabled house, the east door no longer overlaps an east window bay, and ground-floor windows/shutters behind the two 1912 storefront bays were removed; the regular six-bay south rhythm, shutters, gambrel-profile main roof, lower NE rear wing and chimneys are retained. Materials palette judged from sculpt.py (renderer shows textured walls as beige): red-brick WALL [0.55, 0.30, 0.24] with "brick" texture, dark-grey ROOF [0.32, 0.33, 0.36] and near-black ACCENT [0.13, 0.15, 0.14] shutters are correct. Footprint fit stays 3.0 because the outline still merges the later NW block/connector with the historic house and rear wing, so the historic split remains inferred, but it no longer distorts the documented massing. Passes at the bar (mean 3.5, no category below 3, footprint 3.0).
