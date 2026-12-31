---
nrhp_ref: '86003091'
name: Mason, J., Farm
state: delaware
county: new_castle
city: Newark
address: DE 82 S of Way Rd.
gers_id: dde10607-00b7-4bb1-a1e3-aa536d465af8
overture_version: 2
status: finished
lon: -75.65137516
lat: 39.798209299999996
eave_height_m: 7.4
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003091.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003091.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003091
anchor:
  lon: -75.65137516
  lat: 39.798209299999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000759b2622b2e952c054089a852ce6434005a4fd0fb0e952c0aabc789a27e64340191b5f20ade952c0af87e5852ae6434089128832afe952c059d306712fe64340759b2622b2e952c054089a852ce64340
  bbox:
  - -75.6514974
  - 39.7980836
  - -75.6511918
  - 39.7983228
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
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

# 86003091 — Mason, J., Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Sec.7 + Photos 33 (barn left/house right from northwest),34 (dwelling, not modelled) viewed. Farm: dated 1827 stone house + stone barn, both contributing; modelled building is the barn: 'bi-level stone building with an incorporated stone straw shed and a frame front wall. The walls are uncoursed fieldstone finished with a pebbled stucco. The barn is situated on a very steep gradient, thus it has only a slight ramp with retaining walls which leads to the center bay entrance.' Tripartite upper level, centre double doors on rollers; 'two cupolas atop the gable roof' (1930s). Photo 33: pale stuccoed-stone gable end NW, long NE front wall with white centre double doors and slight ramp, dark gable roof, two white cupolas.

Match decision: Top candidate chosen: score 72.8, dist 18.0 m, polygon-overlap 1.00, name 'J. Mason Farm', class barn, 365.3 m2 near-square plan fitting barn+incorporated straw shed. House candidate f5a1ad14 (186.3 m2, class house) is the other contributing building, not modelled. Identity confident for barn.
Chosen GERS dde10607-00b7-4bb1-a1e3-aa536d465af8 v2, score 72.8, dist 18.0 m,
area 365.3 m2, Overture height 6.675622463226318, name 'J. Mason Farm', class 'barn',
evidence ['dist 18.0m', 'polygon-overlap 1.00 of footprint', "name-sim 0.83 'J. Mason Farm'"]. NRHP point [-75.6511120879548, 39.79837355423495] (never the anchor).
Anchor = footprint ring vertex-mean (-75.65137516, 39.798209299999996), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form: Bi-level pebbled-stucco stone bank barn, incorporated straw shed in NE half under one gable roof ridge NW-SE, frame NE front wall with centre double doors and slight retaining-wall ramp, two white cupolas.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   battens/quoins/cupolas/porch as documented; lettering not modelled.

Heights: eave 7.4 m, total 12.9 m. Eave 7.4/ridge 11.2 m, cupolas to 12.9 m total from Photo 33 proportions; Overture height 6.68 m below ridge, not used as total.
Uncertainties: Straw-shed/frame-front split within square footprint inferred (seam at u=5.5); SW/SE openings inferred; house excluded.

Stage-5 fix (fixer NF33, judge NJ30 HELD 3.4): largest discrepancy was barn+straw shed as one near-square 18x20 m gable block with shallow pitch. Split into narrower main barn (u -7.3..5.5, eave 7.4/ridge 11.5 m, steeper pitch) plus incorporated straw-shed strip (u 5.5..11.0, lower 6.3 m eave under own shed roof falling NE); centre doors lowered to shed eave, cupolas moved astride main ridge (u=-0.9, bases raised), inferred NW gable doors removed (gable blank in Photo 33, small centred loft window kept). Render checked (cache-NC29/render-stage5-86003091.png). candidate.gltf copied byte-equal to rounds/stage-5.gltf (cmp OK).

## Judge reviews

# Judge — 86003091

Final scores: 3.0/3.0/3.0/4.0/4.0 = 3.4
Verdict: HELD
Largest discrepancy: Barn plus incorporated straw shed modelled as one near-square 18x20 m gable block, losing the narrower barn/shed distinction and shallow roof pitch.
footprintProblem: none

Massing/roof 3.0: bi-level form, NW-SE gable ridge, slight ramp and two cupolas present, but single square volume reads broader/shallower than Photo 33. Openings/bays 3.0: centre NE double doors correct; three NW gable doors and SW/SE stable doors are inferred where Photo 33 gable is essentially blank. Features 3.0: white cupolas are sunken into the roof slope with dark pyramid caps rather than sitting prominently on the ridge; ramp is stepped blocks. Materials/color 4.0: pale pebbled-stucco palette (0.78,0.74,0.66, stucco texture), white frame-front/cupola trim and dark roof match text/photo. Footprint fit 4.0: square plan exactly fills the 365 m2 named barn footprint, ramp projects NE.

Identity: confident for barn — Overture-named 'J. Mason Farm', class barn; dated stone house excluded. Separate critical judge, did not sculpt; candidate rendered and compared with cache-NC29 Photos 33-34 and Section 7.

## Re-judge NR27 (stage-5, independent; did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.0/4.0/4.0 = 3.6
Verdict: PASS
Largest discrepancy: Cupolas are small with dark pyramid caps and one reads sunken/fin-like against the shed roof in render; ramp is stepped trim blocks and white centre doors/frame front do not read white.
footprintProblem: none

candidate.gltf verified byte-identical to rounds/stage-5.gltf (cmp OK) and rendered; compared with cache-NC29 Photo 33/Section 7 and prior JUDGE.md (3.0/3.0/3.0/4.0/4.0 HELD). Stage-5 fix verified: narrower main barn (u -7.3..5.5, eave 7.4/ridge 11.5 m, steeper pitch) plus incorporated straw-shed strip (u 5.5..11.0, 6.3 m eave, own shed roof) replaces the near-square block, so massing/roof 3.0→3.5; invented NW gable doors removed leaving blank gable with small loft window as Photo 33, centre NE double doors retained, so openings/bays 3.0→3.5 (SW/SE doors still inferred). Features 3.0: two cupolas now astride main ridge (u=-0.9) but small/dark-capped vs prominent white cupolas in Photo 33, ramp stepped. Materials/color 4.0 from sculpt.py: pale pebbled-stucco WALL=[0.78,0.74,0.66] stucco texture, white trim frame front/cupolas, dark roof. Footprint 4.0: barn+shed fills 365 m2 named footprint, ramp projects NE. No material regression vs stage-3; split and blank gable are improvements, shed-roof junction fin is the main new artifact. Identity: confident for barn — Overture-named 'J. Mason Farm', class barn; dated stone house excluded.
