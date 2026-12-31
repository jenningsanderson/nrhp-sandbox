---
nrhp_ref: '73000487'
name: Eden Hill
state: delaware
county: kent
city: Dover
address: W end of Water St.
gers_id: eb700c2d-0076-4060-b43a-b613a88b5249
overture_version: 2
status: finished
lon: -75.53676156666667
lat: 39.15165943333333
eave_height_m: 6.8
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000487.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000487.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000487
anchor:
  lon: -75.53676156666667
  lat: 39.15165943333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000078b471c45ae252c05f27f56569934340019b18375ae252c0dd96c80567934340a913d04458e252c077cb1f1d6893434014ad815259e252c0f2086ea46c934340d1274dde5be252c00b7f86376b934340dda7f45d5be252c012d264106993434078b471c45ae252c05f27f56569934340
  bbox:
  - -75.5368572
  - 39.1515815
  - -75.5366375
  - 39.151753
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: f90b8faf-38c8-410f-81cb-2cd05c0abb90
  judge_agent: c5dcf4f0-eed5-4ceb-bfbb-49de42ad488d
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000487 — Eden Hill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos pp.1-2 viewed (single front view from east). Sec.7: two principal sections - double-pile side-hall structure to south, lower two-room section to north, small mid-19th-c. office adjoining dining room to north; stuccoed facade faces east, division between three-bay south section and two-bay north portion discernible, entry in center bay with reeded entablature, box cornice across frontage, water-table evidence on north section; west rear wall brick three-course English bond with box cornice and two doors; south gable wall dominated by two chimneys, attic window and two second-story windows, two doors to garden. Photo: white stucco, dark shutters, south block left with entry, north block right slightly lower/projecting, small gabled office appendage at north end, two tall chimneys.

MATCH: Top candidate score 38.4, dist 1.6 m, area 203.7 m2; footprint in facade frame is a clean two-depth plan (south section shallower to rear, north section deeper) matching the two-section description. Eden Hill Medical Center candidate (148 m, 4584 m2) rejected by size/use. East facade modelled on v-min edge, south gable at u-min. Anchor unverified.

Identity confidence: probable (dist 1.6 m, two-section plan fit). Chosen GERS eb700c2d-0076-4060-b43a-b613a88b5249 v2,
score 38.4, dist 1.6 m, area 203.7 m2,
Overture height 5.319311618804932, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
evidence ['dist 1.6m']. NRHP point [-75.53662602499998, 39.15163119600004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.53676156666667, 39.15165943333333), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/porches/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.8 m, total 9.9 m. South section eave 6.8/ridge 9.9 m, lower north section eave 6.0/ridge 8.7 m (Photo front-from-east proportions, two stories each). Overture height 5.32 m is below eaves, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 (fix round, HELD 3.40)
Judge's largest discrepancy: roofs too shallow/hip-like at junction vs steep gables in east-front photo. Steepened both roofs: south ridge 9.9→10.8 m, north ridge 8.7→10.0 m (ridge step at junction retained, south higher as photographed); chimneys raised accordingly (total 11.4 m in sculpt.py; front-matter total_height_m superseded). Related: north office appendage depth 1.6→1.2 m (less footprint overhang); rear brick overlay extended to south rear segment. Regression check: openings/bay rhythm unchanged and regular, no added complexity; render viewed — two distinct steep gabled roofs, office subordinate. candidate.gltf = rounds/stage-5.gltf.

## Judge reviews

# Judge — 73000487 Eden Hill (separate critical judge, KJ2 retry)
Final scores: 3.0/4.0/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: Two-section roofs are too shallow/hip-like at their junction (especially the deep north section) versus the steep gabled roofs in the east-front photo.
footprintProblem: too-big
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: East five-bay stucco facade (three-bay south with centre entry, two-bay lower north), dark shutters, box cornice, water table, entry entablature, south-gable attic/second-story windows and garden doors, and two south chimneys all match text/photo; openings are regular. Massing suffers from the 14 m-deep north volume and shallow roof pitch, rear brick is only a dark overlay on one segment, and the small north office appendage sits partly outside the footprint. Identity: probable, not certain — 1.6 m from NRHP point, no Overture name, but the two-depth footprint plan matches the documented two-section house and the large medical-center candidate was rightly rejected.

## Re-judge stage 5 (separate judge KR6, did not sculpt/fix)
Re-judge scores: 3.5/4.0/3.5/3.5/3.0 = 3.50
Verdict: PASS
Largest discrepancy: The deep north volume's roof still merges hip-like into the south roof at the junction in render, and the small north office appendage still projects outside the footprint.
footprintProblem: too-big
Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Justification: Stage-5 steepening (south ridge 10.8 m, north 10.0 m, ridge step retained) now matches the east-front photo's roof-rise-to-wall proportions and the two sections read as distinct gabled volumes; this is a genuine improvement over stage 3 with no regression — five-bay east facade (three-bay south with centre entry, two-bay lower north), regular shuttered sash, box cornice, water table, entry entablature, south-gable attic/second-story windows and garden doors, and chimneys are unchanged and regular. Rear brick overlay was extended but renders as a near-black accent rather than brick red, capping materials. Office depth reduction lessens but does not eliminate the footprint overhang, so footprint fit stays at the pass floor. Identity: probable, not certain — 1.6 m from NRHP point, no Overture name, but the two-depth footprint plan matches the documented two-section house and the large medical-center candidate was rightly rejected. Candidate verified identical to rounds/stage-5.gltf and rendered for this re-judge.
