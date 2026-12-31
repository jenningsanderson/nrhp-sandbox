---
nrhp_ref: '06000640'
name: Bassett Lodge and Range Cafe
state: nebraska
county: rock
city: Bassett
address: 205 Clark
gers_id: fb0a8007-6e97-4652-bdad-d186e3c2b21a
overture_version: 2
status: finished
held_reason: null
lon: -99.53818013
lat: 42.58516753
eave_height_m: 6.8
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000640.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000640.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000640
sculpt: sculpt.py
anchor:
  lon: -99.53818013
  lat: 42.58516753
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000929b3cc06ee258c0b5fb5580ef4a454066834c3272e258c091819774ef4a4540e3e94b2572e258c072f7de84e74a45407e1ea33c73e258c01ef98381e74a45402a20483973e258c043c13170e54a4540e810dd5875e258c00805a568e54a4540ee15cc4e75e258c0768bc058df4a4540c0e556ad71e258c0c3842c66df4a45407e24dbaf71e258c046d3d9c9e04a454039b297126ee258c093cc45d7e04a454003290c256ee258c046387705ec4a45404abec8ba6ee258c087f9f202ec4a4540929b3cc06ee258c0b5fb5580ef4a4540
  bbox:
  - -99.5384123
  - 42.584941
  - -99.5379683
  - 42.585434
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 43eb630e-a45b-4171-8ae2-4ed56d41ab99
  judge_agent: 9aef2fda-54e7-4574-ad8b-9eb0b5d1b088
  fix_agent: 18e3edde-d8ba-47a2-a419-e3ea0a8da74e
  rejudge_agent: 5ee91ae2-8fae-4495-858c-6e7d3881fd33
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000640 — Bassett Lodge and Range Cafe

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: judge HELD (see JUDGE.md); stage-5 fix awaiting separate re-judge.

## Evidence

Section 7 + Photos 1-2 viewed (SE rounded corner; E main facade). 1949-51 two-story Streamlined Art Moderne hotel/cafe, U-plan approx. 90x120ft main block, blonde brick + multicolored stone over concrete masonry, flat standing-seam steel roof, no cornice/eaves, dark-brick bands outlining windows, small dark-brick diamonds on facade, main (east) facade flat aluminum canopy wrapping rounded southeast corner with wraparound clear glass first floor + glass block second floor, rounded corners + vertical glass-block bands flanking centered hotel entrance, cafe entrance at northeast corner, two neon signs (vertical Bassett Lodge blade above hotel entrance extending above roofline; half-circle Range Cafe sign), north facade plain/irregular second-floor windows, southeast wing + manager apartment + courtyard, stucco remnant of original hotel on south.

## Match decision

Chosen GERS `fb0a8007-6e97-4652-bdad-d186e3c2b21a` v2, score 90.0, dist 0.0 m,
area 1347.6 m², sources OpenStreetMap, Microsoft ML Buildings. Score 90.0 point-in-footprint, margin 80.7; 1347.6m2 U-shaped outline (36.4x54.5m bbox) includes main block + southeast wing/courtyard walls, larger than 90x120ft main rectangle as documented. Identity confident; outline modelled as prism, not forced rectangle.
Anchor = footprint ring vertex-mean (-99.53818013, 42.58516753), never the NRHP point
(-99.53813085999997, 42.58520633300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 36.4×54.5 m frame (u at 0.0°),
   roof/massing per nomination and photos (see sculpt.py docstring).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, columns/porch/canopy/signage/chimneys/steps
   as documented; lettering not modelled.
5. Fix round (judge HELD 3.40, footprint too-big): uniform U-prism split -- ancillary west/courtyard wing stepped down to one story (3.8 m), main block stays two-story with chamfered SE corner behind rounded cylinder; west, south-wing, courtyard-entry, west-face-of-main and north-lower fenestration added; second dark-brick band + dark-brick diamonds between east upper windows. Regression: east facade identity elements (canopy, glass block, both signs) unchanged.

Heights eave 6.8 m / total 7.1 m. Eave 6.8m/total 7.1m two-story Moderne form; Overture height 6.08m; vertical sign rises to ~9m (not building total).
Palette wall [0.76, 0.66, 0.5], roof [0.45, 0.47, 0.49], accent [0.16, 0.22, 0.25],
texture brick, from evidence above. Gaps/inference are flagged in
held_reason, evidence and match decision; unseen elevations follow the
documented rhythm.

## Judge reviews

# Judge — 06000640 Bassett Lodge and Range Cafe (independent judge ne1-4, did not sculpt)

Scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: The full U-shaped footprint is extruded as a uniform two-story prism, so ancillary southeast wing/courtyard walls read at full hotel height while west and courtyard elevations are left essentially blank.
footprintProblem: too-big

Evidence checked: nomination Section 7 text and Photos 1-2 in cache-ne1-4 (southeast rounded corner; east main facade), candidate render, sculpt.py/README.
Critique: East front captures the identity well — flat aluminum canopy, rounded southeast corner with glass block, vertical glass-block bands flanking the centred hotel entrance, cafe entrance at the northeast, vertical Bassett Lodge blade sign rising above the roofline and Range Cafe sign block (lettering correctly not modelled), blonde brick, no cornice/eaves. Deductions: footprint (1,347.6 m2, 36.4x54.5 m bbox) is larger than the documented ~90x120 ft main block because it includes southeast wing/courtyard, and modelling the whole outline at eave 6.8 m overstates those parts; roof is overlapping flat slabs; north facade gets only four upper windows and west/courtyard walls none, against a hotel's room-window rhythm; dark-brick window bands/diamonds are a single token band; square prism corner remains behind the rounded-corner cylinder. East window rhythm is regular; silhouette check: both signs present in correct positions, no invented chimneys/dormers. Fix: step ancillary wings down, fenestrate west/courtyard elevations per Section 7, strengthen dark-brick banding.

## Re-judge (independent, did not sculpt/fix; stage-5 candidate = stage-5.gltf)
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Overture U-outline (1,347.6 m2) remains larger than the documented ~90x120 ft main block, incorporating southeast wing/courtyard; flat roof slabs and simplified signs/rounded corner read coarsely.
footprintProblem: too-big
Critique: Stage-5 steps ancillary west/courtyard wing to one story (3.8 m) instead of uniform two-story U-prism, chamfers SE corner behind rounded cylinder, and fenestrates west/south-wing/courtyard/west-face-of-main/north-lower elevations; second dark-brick band and facade diamonds added. East identity retained: canopy, glass-block corner/bands, centred hotel and NE cafe entrances, vertical blade + Range Cafe signs (lettering not modelled), blonde brick, no cornice. Regression check vs stage-3: east facade unchanged, window rhythm regular, no invented chimneys/dormers; added fenestration follows hotel room rhythm. Identity confident (point-in-footprint); footprint oversize noted, not fatal.
