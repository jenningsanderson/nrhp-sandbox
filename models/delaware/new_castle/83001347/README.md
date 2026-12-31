---
nrhp_ref: '83001347'
name: Deer Park Farm
state: delaware
county: new_castle
city: Newark
address: 48 W. Park Pl.
gers_id: c1d464fb-b2b5-46ac-a7d9-8e9c7e09e95c
overture_version: 2
status: finished
lon: -75.75547507142858
lat: 39.674889071428574
eave_height_m: 10.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001347.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001347.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001347
anchor:
  lon: -75.75547507142858
  lat: 39.674889071428574
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000677dca3159f052c07fc2d9ad65d64340b51a12f758f052c0779d0df967d64340e3361ac05bf052c08fc536a968d64340e31c75745cf052c093c9a99d61d643405a677c5f5cf052c010eb8d5a61d64340b398d87c5cf052c0c381902c60d64340085becf659f052c04c512e8d5fd64340f6effacc59f052c0fe7f9c3061d643403222516859f052c0228ac91b60d64340971b0c7558f052c04b1de4f560d6434080f3e2c457f052c03ab2f2cb60d6434027c286a757f052c0e62329e961d64340800d881057f052c0ebe0606f62d643405055a18158f052c0f5f23b4d66d64340677dca3159f052c07fc2d9ad65d64340
  bbox:
  - -75.755645
  - 39.674791
  - -75.755314
  - 39.675069
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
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

# 83001347 — Deer Park Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text pp.23-25: 'three-story, brick, Greek Revival dwelling...center-hall, double-pile'; 'two-story wing on the west endwall...small one-story on the east endwall'; 'facade of the flat-roofed main block has a symmetrical five-bay arrangement and a full length, one-story porch'; 'Six fluted Doric columns'; windows 6/6 first, 6/12 eight-foot second (balcony access), 3/3 third; 'wide belt-course between second and third stories'; stuccoed, whitewashed. Photos pp.1,3 (view from west): columned porch, tall second-floor windows, 1-story east wing.

Match decision: Top candidate accepted provisionally: score 38.1, dist 1.9 m, but area 590 m2 is oversize/merged (main+wings+rear additions in one polygon, diagonal NE edge); no Overture name. Next candidates >230 m away, so no reassignment. Model fills main block, porch strip (south v-10.9..-6), east 1-story library and lower rear/west volumes inside the polygon; rear split inferred.
Identity confidence: medium - point/address convergence, oversize merged footprint, facade orientation inferred south to W. Park Pl.. Chosen GERS c1d464fb-b2b5-46ac-a7d9-8e9c7e09e95c v2,
score 38.1, dist 1.9 m, area 590.0 m2,
Overture height 5.852085113525391, name None, evidence ['dist 1.9m'].
NRHP point [-75.75541307099996, 39.67502178700005] (never the anchor).
Anchor = footprint ring vertex-mean (-75.75547507142858, 39.674889071428574), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form: 3-story flat-roofed 5-bay stucco main block, 6-column Doric porch, belt course, 2-story west/rear wing, 1-story east library wing.
1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   porches/chimneys/dormers as documented.

Heights: eave 10.2 m, total 11.0 m. Three stories, 12-ft first-floor ceilings (Text p.24): eave 10.2 m, shallow/flat roof to 11.0 m; Overture height 5.85 m rejected as partial.
Uncertainties: Footprint merged/oversize; rear volume heights/split and false windows not modelled individually; chimney positions not documented in excerpt/photos.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage-5 fix (judge NJ22, HELD 3.2)
Documented scale inside the merged footprint: east library wing shrunk
from c.10x9 m to a small 1-story 5.4x6.5 m wing at the photo scale (front
window + door, east window); the invented flat rear volume filling the
diagonal NE lobe was deleted and that footprint area left unfilled; the
2-story west wing stands as the NW lobe behind the west endwall
(dining/kitchen + four rooms) with regular 6/6 west-wall sash added.
Undocumented chimneys removed (none in the photo roofline). Regression
check: 5-bay south facade, six Doric columns, belt course and tall
2nd-floor windows unchanged; no new complexity. candidate.gltf =
rounds/stage-5.gltf (cmp clean), render checked against the west-view
photo: main block + porch dominant, small east wing, west wing behind.

## Judge reviews

# Judge NJ22 — 83001347 Deer Park Farm

Final scores: 2.5/3.5/3.5/4.0/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Oversize merged footprint drives a huge 1-story east block and invented flat rear volumes, while the documented 2-story west wing is displaced to a north lobe.
footprintProblem: merged

Justification: Massing/roof 2.5: 3-story flat-roof main block is recognisable, but east library (c.10x9 m) dwarfs the small 1-story east wing in the west-view photo and rear split is invented. Openings/bays 3.5: regular symmetrical 5-bay south facade with tall 2nd-floor and smaller 3rd-floor windows matches text/photo; west-end 3-bay rhythm is inferred. Features 3.5: six Doric columns, full-length porch/entablature, balcony rail and belt course present; chimneys undocumented. Materials/color 4.0: WALL stucco palette [0.90,0.87,0.80], embedded wall texture averages pale cream (228,221,203) for whitewashed stucco, roof baseColorFactor [0.35,0.36,0.38]; wall material itself carries baseColorTexture, no baseColorFactor. Footprint fit 2.5: 590 m2 merged polygon (main+wings+rear additions, diagonal NE edge) does not cleanly equal the documented house.

Identity: Medium confidence: 1.9 m point/address convergence and next candidates >230 m away support identity, but no Overture name and merged footprint leave facade/wing split provisional.

## Re-judge NR17 (separate judge, did not sculpt/fix; stage-5)
Re-judge scores: 3.5/3.5/3.5/4.0/3.0 = 3.5
Verdict: PASS
Largest discrepancy: Merged footprint still leaves the diagonal NE lobe unfilled and the 2-story west wing reads as a bulky flat-roof block behind the main house.
footprintProblem: merged
Justification: Candidate (=rounds/stage-5.gltf, cmp clean) rendered to judge-scratch-NR17 and compared with cache-NC22 photos + prior JUDGE.md. Stage-5 fix verified: east library wing is now a small 1-story wing at photo scale, invented flat rear volume deleted, undocumented chimneys removed; 5-bay facade, six Doric columns, belt course and tall 2nd-floor windows unchanged (no regression). Materials palette: stucco texture, WALL [0.90,0.87,0.80] whitewashed stucco, roof [0.35,0.36,0.38], trim [0.88,0.83,0.72] (wall baseColorFactor null, textured). Footprint remains a merged polygon with inferred splits. Identity: medium confidence, as prior judge.
