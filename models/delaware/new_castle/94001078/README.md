---
nrhp_ref: '94001078'
name: Hickman Blacksmith Shop and House
state: delaware
county: new_castle
city: Marshallton
address: 1201 and 1203 Greenbank Rd.
gers_id: 849e0ab3-3122-4cce-a9f3-21553b26177e
overture_version: 2
status: finished
lon: -75.63809432000001
lat: 39.72896222
eave_height_m: 3.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001078
anchor:
  lon: -75.63809432000001
  lat: 39.72896222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000aa4ab615d6e852c0d372fb404ddd434069bae875d5e852c08487c4984fdd43403f7a1e37d7e852c0067a4db450dd43404a6a57d7d7e852c05565845c4edd4340aa4ab615d6e852c0d372fb404ddd4340
  bbox:
  - -75.6381739
  - 39.7289201
  - -75.6380286
  - 39.7290254
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001078 — Hickman Blacksmith Shop and House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Sec.7: complex of c.1899 blacksmith shop + c.1860 side-passage Stick-trim house, oriented to Greenbank Rd, house set back/uphill. Shop: rectangular frame 1.5-story approx 23x29 ft, 2 bays, main entrance gable end facing Greenbank Rd (east), high stone foundation painted white, white cedar weatherboard, forest-green corner boards/trim, prominent gable roof green folded-seam metal (1940s, exposed rafters), east pair beaded-board sliding doors covering 20'4" opening with narrow pent roof, pair 12-light loft windows east gable, north elevation four 12-light fixed main windows + four 6-light loft windows, south/west first floor banked no openings, south loft three windows + four pigeon holes, west loft double doors 7'9.5" with four steps, small cupola centre ridge with horse weathervane. House 24'6"x19' + rear additions to 35' deep, 3-bay east facade, shed porch, Stick gable trusses. Photos pp.1,3,5 shop, 9-15 house viewed.

Identity confidence: confident for the blacksmith shop (Overture name 'Hickman Blacksmith Shop', score 48.3, gable front east to Greenbank Rd); the house (candidate 'Hickman House' 33.2, west/uphill) is NOT modelled — matched footprint is the shop only. Chosen GERS 849e0ab3-3122-4cce-a9f3-21553b26177e v2,
score 48.3, dist 12.2 m, area 85.7 m2,
Overture height 3.5687437057495117, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Hickman Blacksmith Shop",
evidence ['dist 12.2m', "name-sim 0.82 'Hickman Blacksmith Shop'"]. NRHP point [-75.63793080799996, 39.72888881500006] (never the anchor).
Match decision: Top candidate kept (score 48.3>=34): named 'Hickman Blacksmith Shop', 12.2 m, 85.7 m2 (documented 23x29 ft=62 m2, footprint 10.0x8.6 m somewhat oversize, flagged in report); complex modelled as matched building only (shop), house candidate 4b6c9b10 flagged not modelled. Footprint u-5.97..4.0/v-3.43..5.15 (ANG -22 deg, front gable u east, north side v max).
Anchor = footprint ring vertex-mean (-75.63809432000001, 39.72896222), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 3.8 m, total 7.6 m. Shop eave 3.8 m, gable ridge 6.4 m, cupola/vane 7.6 m from 1.5-story 23x29 ft form + Photos pp.1,3,5; Overture height 3.57 m approx eave.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge NJ33 (independent, did not sculpt) — 94001078 Hickman Blacksmith Shop and House
Final scores: 3.5/4.0/3.5/4.5/3.0 = 3.7
Verdict: PASS
Largest discrepancy: The c.1860 house half of the listing is not modelled, and the shop footprint (10.0x8.6 m, 85.7 m2) is oversize vs documented 23x29 ft (62 m2).
footprintProblem: too-big

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: 1.5-story gable-front shop with pent roof, ridge cupola and high foundation matches Sec.7/Photos pp.1,3,5. Openings are faithful: near-full-width east sliding doors, east loft pair, north four main + four loft windows, south loft windows and four pigeon holes over a banked blank wall, west loft double doors with steps. Horse weathervane reduced to a post and shop sign absent. Materials scored from sculpt.py: white clapboard, forest-green folded-seam metal roof and green corner/eave trim are exact. Footprint shape, orientation and name are right but roughly 38% oversize in area, hence footprint fit at the bar.
Identity confidence: confident for the blacksmith shop (Overture name, gable front east to Greenbank Rd); house not modelled.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
