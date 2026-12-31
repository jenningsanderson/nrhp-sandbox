---
nrhp_ref: '93000887'
name: Pyle, Joshua, House and Wagon Barn
state: delaware
county: new_castle
city: Wilmington
address: 2603 Foulk Rd., Brandywine Hundred
gers_id: b833c566-cab3-496c-9659-4e9f6fca1d73
overture_version: 2
status: held
lon: -75.50027434
lat: 39.82916116
eave_height_m: 4.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000887.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000887.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000887
anchor:
  lon: -75.50027434
  lat: 39.82916116
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bc8564b705e052c05f5feb5223ea4340031ebd8605e052c0c6c03a8e1fea4340e10b93a902e052c03d9578e51fea434099733ada02e052c0d63329aa23ea4340bc8564b705e052c05f5feb5223ea4340
  bbox:
  - -75.5003489
  - 39.829088
  - -75.5001625
  - 39.8292134
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000887 — Pyle, Joshua, House and Wagon Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Sec.7: c.1840 stone two-story centre-hall double-pile house 38x30 ft (south facade, east endwall to Foulk Rd, c.1900 wraparound porch, stuccoed/whitewashed, 6/6 sash, paired parapet chimneys, pedimented dormers) AND adjacent bi-level Wagon Barn between house east endwall and Foulk Rd, 22x30 ft, gable-roofed, stone on three sides stuccoed/whitewashed, frame east endwall with whitewashed vertical boards, wagon entrance east (sliding garage door replacing side-hinged doors), two 9-light casements upper east, upper level accessed west (batten door, 3/6 sash either side, five stairs), south lower batten door. Photos pp.1,3 (house+barn),5,7,9 house, 29 wagon barn upper level, 31 barn upper door viewed.

Identity confidence: confident for the wagon barn (exact Overture name 'Joshua Pyle Wagon Barn', east of house candidate, toward Foulk Rd as Sec.7); the dwelling house is NOT modelled — matched footprint is the barn only. Chosen GERS b833c566-cab3-496c-9659-4e9f6fca1d73 v2,
score 37.0, dist 20.6 m, area 193.6 m2,
Overture height 5.249329566955566, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Joshua Pyle Wagon Barn",
evidence ['dist 20.6m', "name-sim 0.70 'Joshua Pyle Wagon Barn'"]. NRHP point [-75.50049137899998, 39.82894592400004] (never the anchor).
Match decision: Top candidate kept (score 37.0>=34): named 'Joshua Pyle Wagon Barn', 20.6 m, 193.6 m2, east/north of NRHP point toward road, consistent with barn position; complex modelled as matched building only (barn), house flagged not modelled (unnamed candidate 801d3707 west is presumably house). Footprint 15.0x12.8 m is far larger than documented 22x30 ft (6.7x9.1 m) — oversize flagged; model rooted in footprint per system, proportions stretched.
Anchor = footprint ring vertex-mean (-75.50027434, 39.82916116), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.0 m. Wagon barn eave 4.6 m, gable ridge 7.0 m from bi-level two-storey section + Photos pp.3,29; Overture height 5.25 m between eave and ridge, not used as total.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 fix (fixer NF36, judge NJ33 HELD 2.5/3.0/2.5/3.5/2.0=2.7)
Largest discrepancy was the 15.0x12.8 m footprint (>3x documented 22x30 ft barn) stretching all proportions, house not modelled. Fix: barn rebuilt at documented 22x30 ft (6.71x9.14 m, u -0.14..9.0 / v -4.63..2.08), east frame endwall kept at footprint east/road edge and v centred on footprint, so roof pitch/bay spacing are true-scale; sliding wagon door (3.4 m, seam+track, proud of frame endwall), upper east 9-light casements, west upper batten door (sill 2.3 m) with flanking 3/6 sash and five stairs from bank grade, south lower batten door only — invented north/south windows removed. Banked bi-level section restored with stepped west/north bank (west grade 1.35 m, west reads one story). Dwelling house still NOT modelled: matched GERS is the barn only and the house is a separate footprint, so adding it would break the index/GERS identity; flagged here for a possible rematch/complex decision, not silently absorbed. Render checked (pipeline render + z-buffer SE/NW in cache-NC34): steep true-scale gable, east sliding door/casements, blank north, banked west door/stairs read correctly; pipeline painter-sort occlusion is pre-existing. `rounds/stage-5.gltf` byte-equal to candidate (`cmp` OK).

## Judge reviews

# Judge NJ33 (independent, did not sculpt) — 93000887 Pyle, Joshua, House and Wagon Barn
Final scores: 2.5/3.0/2.5/3.5/2.0 = 2.7
Verdict: HELD
Largest discrepancy: Footprint 15.0x12.8 m (193.6 m2) is over 3x the documented 22x30 ft wagon barn, stretching all proportions, and the dwelling house is not modelled at all.
footprintProblem: too-big

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Gable-roofed bi-level barn form, east sliding wagon door with seam/track, upper east casements, west upper batten door with flanking sash and five stairs, and south lower door follow Sec.7/Photos pp.3,29,31, but at footprint scale the span/pitch and bay spacing are badly stretched, the banked bi-level section is flattened to grade, north/south windows are invented, and the c.1840 house (the main resource) is absent. Materials scored from sculpt.py: pale stone texture for stuccoed/whitewashed stone, trim frame east endwall and grey roof are plausible.
Identity confidence: confident for the wagon barn (exact Overture name, east toward Foulk Rd as Sec.7); low as a model of the whole listing because the house is missing.

## Re-judge NR30 (independent, did not sculpt/fix) — stage-5
Candidate verified byte-identical to rounds/stage-5.gltf (cmp OK); rendered candidate and compared with cache-NC34 nomination text/photos and prior JUDGE.md (NJ33 HELD 2.5/3.0/2.5/3.5/2.0 = 2.7).
Re-judge scores: 3.0/4.0/3.0/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: The c.1840 dwelling house (the main resource) is still not modelled, and the true-scale 22x30 ft barn now underfills the oversize 15.0x12.8 m footprint.
footprintProblem: too-big

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Stage-5 is a real improvement with no regression in the barn itself: rebuilt at documented 22x30 ft (6.71x9.14 m) with steep true-scale gable, east frame endwall at the road edge, sliding wagon door with seam/track, two upper east casements, west upper batten door with flanking 3/6 sash and five stairs, south lower batten door only, invented north/south windows removed, and banked west/north grade restoring the bi-level section (Sec.7, Photos pp.3,29,31). Openings are now regular and documented. It remains below the bar because massing/features are capped by the absent house, the pale stepped bank slabs read as oversized platforms, and footprint fit is still poor: the model occupies only the eastern/central part of a footprint over 3x the documented barn area, so it does not root in the matched polygon. Materials scored from sculpt.py palette/texture, not the flat render: WALL [0.88,0.85,0.78] stone texture for stuccoed/whitewashed stone, trim frame east endwall, dark grey roof [0.25,0.25,0.26] are plausible.
Identity confidence: confident for the wagon barn (exact Overture name 'Joshua Pyle Wagon Barn', east toward Foulk Rd as Sec.7); low as a model of the whole listing because the dwelling house is missing.
