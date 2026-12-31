---
nrhp_ref: '73000490'
name: Tyn Head Court
state: delaware
county: kent
city: Dover
address: E of Dover on S. Little Creek Rd.
gers_id: 88753ecc-3f54-4185-b5c5-121105fec8ac
overture_version: 4
status: finished
lon: -75.476253875
lat: 39.154497649999996
eave_height_m: 3.5
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000490.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000490.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000490
anchor:
  lon: -75.476253875
  lat: 39.154497649999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000f362b917ade52c08e4b0b4dc8934340d27366167cde52c0d673d2fbc6934340fcf5af517bde52c083c366dbc49343400318e0cc79de52c03b9b9f2cc69343400f362b917ade52c08e4b0b4dc8934340
  bbox:
  - -75.4763237
  - 39.1544451
  - -75.4761841
  - 39.1545502
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: f90b8faf-38c8-410f-81cb-2cd05c0abb90
  judge_agent: dc646ed3-9b69-47b7-a141-8d1540b626dd
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000490 — Tyn Head Court

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos pp.1-4 viewed (south wall, north wall). Sec.7: 'Wethered Court, a three-bay gambrel-roofed structure, is constructed of brick and completely stuccoed'; front/west facade shallow box cornice, bevelled water table, three shed-roofed dormers, rectangular light over entry, segmental-arch basement windows; rear/east facade matches front except no water table/entry light and only two dormers (center and south bays); north facade two asymmetrically placed windows; south facade evidence of removed lower wing, two first-floor windows; south wing removed 1954. Photos: white stucco gambrel house, shed dormers, entry with steps/railing, chimney at north gable.

MATCH: Top candidate score 35.4, dist 4.6 m, area 75.7 m2, 9.2x8.2 m - fits a three-bay gambrel house (car in north-wall photo gives scale). Larger candidates 34 m west (119.8 and 306.7 m2) are farm buildings, rejected by size/form. Front (west) modelled on NW long side (v-max), gambrel gables at u ends. Anchor unverified.

Identity confidence: probable (dist 4.6 m, size/form fit). Chosen GERS 88753ecc-3f54-4185-b5c5-121105fec8ac v4,
score 35.4, dist 4.6 m, area 75.7 m2,
Overture height 3.652327299118042, sources ['Microsoft ML Buildings'], name None,
evidence ['dist 4.6m']. NRHP point [-75.47623256899993, 39.15441710400006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.476253875, 39.154497649999996), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/porches/chimneys/dormers as documented; lettering not modelled.

Heights: eave 3.5 m, total 7.5 m. Wall eave 3.5 m, gambrel break 5.7 m, ridge 7.5 m (Photos south/north walls: one full story + gambrel attic story, raised basement). Overture height 3.65 m is near eave only, not total.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

Stage 5 (fix, HELD 3.3): entry + rectangular over-light + stoop/rail/steps moved from centre to south end bay (u=-3.0, photo p.1), front windows now centre+north bays; removed invented centre attic windows on both gables and second (south) chimney — north gable chimney only; north gable windows equalised to first-floor height, asymmetric positions kept (photo p.3); shed dormers made shallower (1.15 m deep) in gambrel slope. Render checked: single chimney, shallower dormers; front entry on far side of iso view, verified in code. Regression: no added complexity, regular 3-bay rhythm.

## Judge reviews

Final scores: 3.5/2.5/3.0/4.0/3.5 = 3.3
Verdict: HELD
Largest discrepancy: Front entry is centered, but the nomination photo shows the entry in an end bay with two windows in the other bays.
footprintProblem: unsure-match

Independent critical judge (KJ3), did not sculpt. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Compared candidate render and sculpt.py against nomination Text Sec. 7 and Photos pp. 1 and 3 (cache-K2).

Justification: Gambrel massing, white stucco, dark shingles, three front/two rear shed dormers, box cornice, water table, stoop and railing capture the documented house type. But the bay rhythm is wrong where it matters most: photo p. 1 puts the door with rectangular over-light in an end bay, not the center, so dormer/window alignment follows a false center-entry scheme. Invented center attic windows on both gables and a second (south) chimney are not in the text/photos, and the north gable windows are modelled at mismatched heights whereas photo p. 3 shows two first-floor windows asymmetrically placed. Dormers read as boxy inserts rather than shallow shed dormers in the steep gambrel slope.

Identity: Probable, not certain. The 9.2 x 8.2 m plain ML rectangle 4.6 m from the NRHP point fits a three-bay gambrel house and larger farm buildings nearby were reasonably rejected, and the removed south wing is correctly absent; but the footprint is unnamed, hence unsure-match.

## Re-judge stage 5 (KR5, separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/4.0/3.5 = 3.6
Verdict: PASS
Largest discrepancy: Gambrel break reads weakly in render (roof near a steep single gable) and dormers/chimney cap remain boxy/oversized vs photos.
footprintProblem: unsure-match

Justification: Stage-5 fix verified in candidate (=stage-5.gltf) render, sculpt.py and photos pp.1/3: entry with rectangular over-light, stoop/rail/steps now in south end bay with centre+north front windows; invented south chimney and centre attic gable windows removed, single north-gable chimney; north gable windows equalised at first-floor height with asymmetric placement; shed dormers shallower (3 front/2 rear). No regression — regular 3-bay rhythm, white stucco/dark shingle palette, box cornice/water table retained; south gable's small upper window in photo is not restored, a minor loss. Identity probable, not certain: unnamed 9.2x8.2 m ML rectangle 4.6 m from NRHP point, size/form fit, larger farm buildings rejected.
