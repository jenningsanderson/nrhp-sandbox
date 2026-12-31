---
nrhp_ref: '86003093'
name: McCormack, J., Farm
state: delaware
county: new_castle
city: Newark
address: Newport Gap Turnpike N of Mill Creek Rd.
gers_id: a178b063-cb57-47e3-b0ff-57e8a1ca3966
overture_version: 4
status: held
lon: -75.6565967
lat: 39.755018
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003093.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003093.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003093
anchor:
  lon: -75.6565967
  lat: 39.755018
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000620c512a06ea52c034bdc458a6e043405644f23a07ea52c053f64ce5a3e043404527f0f304ea52c036a15a8ea1e0434051ef4ee303ea52c082a8fb00a4e04340620c512a06ea52c034bdc458a6e04340
  bbox:
  - -75.6566913
  - 39.7549303
  - -75.6564873
  - 39.7550765
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003093 — McCormack, J., Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Sec.7 + Photos 16 (dwelling from south, not modelled),17 (barn from east) viewed. Farm: stone house, c.1830 frame-and-stone barn, two contributing outbuildings, seven non-contributing; modelled building is the barn: 'bi-level, stone barn with a frame front wall and a straw shed. There is a shed-roofed addition on the southeast elevation. The stone walls consist of semi-coursed fieldstone with a pebbled stucco finish. Additions are sided with board and batten.' Upper plan three bays by three, centre driveway entered via double doors on rollers; 'three brick arched doorways in the southeast gable end with original board and batten doors'. Photo 17: long vertical-board frame front wall, projecting straw-shed shed roof along front, stone lower level recessed, dark gable roof, SE gable end.

Match decision: Top candidate chosen: score 67.2, dist 2.8 m, polygon-overlap 1.00, 143.9 m2, 14.3x10.0 m plan with long axis NW-SE matching barn ridge/SE gable in text+Photo 17, NW of the house candidates toward Newport Gap Turnpike. No Overture name on any candidate; identity moderate-confident for barn (house/outbuilding candidates rejected by axis/size/position). House and outbuildings not modelled.
Chosen GERS a178b063-cb57-47e3-b0ff-57e8a1ca3966 v4, score 67.2, dist 2.8 m,
area 143.9 m2, Overture height 5.066103458404541, name None, class None,
evidence ['dist 2.8m', 'polygon-overlap 1.00 of footprint']. NRHP point [-75.65666634850642, 39.75507533941393] (never the anchor).
Anchor = footprint ring vertex-mean (-75.6565967, 39.755018), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form: Bi-level stone-and-frame bank barn, stone lower level, vertical-board frame front (NE) wall, projecting board-and-batten straw shed under shed roof along NE front, gable roof ridge NW-SE, three brick-arched SE gable doorways.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (board), trim bands,
   battens/quoins/cupolas/porch as documented; lettering not modelled.

Heights: eave 7.0 m, total 9.8 m. Eave 7.0/ridge 9.8 m from Photo 17 proportions; Overture height 5.07 m below eave, not used as total.
Uncertainties: No named candidate: barn identity rests on NW-SE axis, size and position vs house candidates; straw-shed strip width and NW/SW openings inferred; house/outbuildings excluded.

Stage-5 fix (fixer NF33, judge NJ30 HELD 3.1): largest discrepancy was centre double doors in full-height straw-shed front. Straw shed rebuilt as projecting lean-to: upper board front/end walls only (2.8-5.2 m) with centre bay open, stone piers under front, recessed stone lower level; centre doors moved into frame front wall panel at u=2.02 behind shed roof. Related: third SE brick-arched doorway moved inside main gable (u -4.6,-2.0,0.6), stone lower level/piers now pebbled-stucco accent (0.50,0.46,0.40) not cream trim, battens/arch emphasis dark roof mat. Render checked (cache-NC29/render-stage5-86003093.png). candidate.gltf copied byte-equal to rounds/stage-5.gltf (cmp OK).

## Judge reviews

# Judge — 86003093

Final scores: 3.5/2.5/3.0/3.0/3.5 = 3.1
Verdict: HELD
Largest discrepancy: Centre double doors are placed in the full-height straw-shed front instead of the frame front wall behind the projecting shed roof in Photo 17.
footprintProblem: unsure-match

Massing/roof 3.5: bi-level NW-SE gable barn with NE straw-shed strip and projecting shed roof; shed modelled as full-height facade block rather than lean-to over recessed stone lower level. Openings/bays 2.5: centre doors misplaced into shed front, and third SE brick-arched doorway (u=2.6) falls in the shed end, outside the main SE gable; NW/SW openings inferred. Features 3.0: vertical-board battens and brick-arch emphasis present, SE shed-roofed addition not distinguished. Materials/color 3.0: mid-brown board palette (0.55,0.48,0.40, board texture) plausible for weathered frame front, dark roof right, but stone lower level in fixed cream trim only weakly suggests pebbled-stucco fieldstone. Footprint fit 3.5: 14.3x10.0 m plan exactly fills footprint and axis matches text, but no Overture name/class supports the match.

Identity: moderate-confident only — unnamed footprint chosen by NW-SE axis, size and position versus house/outbuilding candidates; modelled building intended as the c.1830 barn (Photo 17), house excluded. Separate critical judge, did not sculpt; candidate rendered and compared with cache-NC29 Photos 16-17 and Section 7.

## Re-judge NR27 (stage-5, independent; did not sculpt/fix)
Re-judge scores: 3.5/3.0/3.5/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: Centre bay is left as a 4 m open notch in the straw-shed front, whereas Photo 17 shows a continuous vertical-board front wall under the projecting shed roof; SE shed-roofed addition still not distinguished.
footprintProblem: unsure-match

candidate.gltf verified byte-identical to rounds/stage-5.gltf (cmp OK) and rendered; compared with cache-NC29 Photo 17/Section 7 and prior JUDGE.md (3.5/2.5/3.0/3.0/3.5 HELD). Stage-5 fix verified in part: straw shed rebuilt as projecting lean-to (upper board front/end walls 2.8-5.2 m, stone piers, recessed stone lower level), centre double doors moved into recessed frame front wall, third SE brick-arched doorway moved inside main gable (u -4.6,-2.0,0.6), so openings/bays 2.5→3.0 — held at 3.0 for the open centre-bay notch vs Photo 17 continuous front, invented shed-front windows and inferred NW/SW openings. Massing/roof 3.5 (bi-level NW-SE gable barn, projecting shed roof, recessed lower level). Features 3.5: stone piers, vertical battens and brick-arch emphasis now read. Materials/color 3.5 from sculpt.py palette: weathered board WALL=[0.55,0.48,0.40] board texture, pebbled-stucco stone ACCENT=[0.50,0.46,0.40] lower level/piers replacing cream trim, dark roof. Footprint 3.5: 14.3x10.0 m plan fills footprint and axis matches text, but match remains unnamed. No regression vs stage-3 apart from the notch trade-off; mean 3.4 below 3.5 pass bar. Identity: moderate-confident only — unnamed footprint chosen by NW-SE axis, size and position vs house/outbuilding candidates; intended c.1830 barn, house excluded.
