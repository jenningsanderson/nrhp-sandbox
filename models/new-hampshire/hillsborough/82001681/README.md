---
nrhp_ref: 82001681
name: Cragin, Daniel, Mill
state: new-hampshire
county: hillsborough
city: Wilton
address: W of Wilton at Jct. of Davisville Rd. and Burton Hwy.
gers_id: 0ff25780-190d-46fa-a7ac-5e11cbf77db7
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held (hillsborough-3): assumptive reassigned complex
  footprint score 1.3 dist 38.7m, identity unconfirmed, footprint fit 2 (JUDGE stage-5
  re-judge)'
lon: -71.78875415
lat: 42.856639707142854
eave_height_m: 7.0
total_height_m: 21.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001681.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001681.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001681
sculpt: sculpt.py
anchor:
  lon: -71.78875415
  lat: 42.856639707142854
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000009203763579f251c07444be4ba96d4540eacc3d247cf251c02d98f8a3a86d45406778584d7cf251c06d533c2eaa6d4540c52f06207ff251c038e4558ca96d45409b0f19a07ef251c0cf87c2c2a46d45409652e1197ef251c0be78f5e0a46d45401f95acd47df251c0f4c53945a26d454074e492f47af251c07d337beaa26d45405cfee8407bf251c09f45a5c7a56d45403ea3be767af251c004aff1f4a56d4540bcc4a2337af251c0c4b12e6ea36d4540291a10c674f251c0765666a5a46d4540dcc1e33675f251c0dffab0dea86d4540bc54111379f251c063693b01a86d45409203763579f251c07444be4ba96d4540
  bbox:
  - -71.7890091
  - 42.8565146
  - -71.7883773
  - 42.856756
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity_held (hillsborough-3): assumptive reassigned
    complex footprint score 1.3 dist 38.7m, identity unconfirmed, footprint fit 2
    (JUDGE stage-5 re-judge)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001681 — Cragin, Daniel, Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Connected mill complex 1817-late additions: original mortise-tenon on brick/stone, later dormer, late-19c first addition brick foundation, massive 70ft 1891 chimney + smaller brick chimney, sawmill addition pre-1902 dry stone, printing shop top floor, veneer/metal-lathe/kiln/gas-engine smaller additions, barn across stream excluded. Photos: garage/lumber shed/barns (separate) and SW view main mill NE elevation over pond - multi-gable shingled/clapboard blocks, many multi-pane windows, tall chimney.

## Match decision

assumptive reassigned: REJECT top ddb01433 46m2 shed/garage dist21 and 4f10bc2c 124m2 barn dist22 (too small for complex); chosen 0ff25780 score1.3 dist38.7 area851 NW connected-complex footprint, size/form convergence in 25-50m band; identity_held=true. Chosen GERS `0ff25780-190d-46fa-a7ac-5e11cbf77db7` v2, score 1.3,
dist 38.7 m, area 851.0 m². Anchor = footprint ring vertex-mean
(-71.78875415, 42.856639707142854), never the NRHP point [-71.78827969399998, 42.85624401600006].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 4.8°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/columns/balustrade, tower/
   dormer/steps as documented; lettering not modelled.

5. Stage-5 fix (judge 2.2, largest: articulate connected additions, attach 70 ft chimney, dense multi-pane openings): offset/stepped block plans (sawmill projecting south, kiln stepped down east, veneer/metal-lathe sheds north), 21.3 m stack moved onto sawmill north wall with square base, dense regular multi-pane windows added on north/east/south, second dormer. Identity/footprint (38.7 m, score 1.3) remains held/unverified — geometry only.

Heights eave 7.0 m / total 21.3 m from nomination form and
photo proportion. Unseen elevations follow documented rhythm; gaps flagged in
match decision. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82001681 Cragin, Daniel, Mill
Judge agent: ed95268d-a095-4f70-9066-055bf6d286cd
Final scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: Verify the 38.7 m, score-1.3 complex footprint first; then articulate the connected mill additions and attach/place the 70 ft chimney and dense multi-pane openings from the photos.
footprintProblem: unsure-match

Four stepped gable blocks, shingle-brown walls, one dormer, smaller chimney and 21.3 m (70 ft) brick chimney gesture at the connected mill complex, but blocks are a regular linear chain, not the documented accretion of original mill, sawmill, printing shop, kiln and smaller additions.
Windows are sparse regular rows on south/west only versus many multi-pane openings on the photographed elevations; most complex features are absent.
Identity rests on size/form convergence after rejecting shed/barn candidates, with identity_held at 38.7 m—footprint fit cannot pass without independent confirmation.

## Re-judge after stage 5
Re-judge scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Verify the 38.7 m, score-1.3 complex footprint identity; geometry cannot pass until the match is independently confirmed.
footprintProblem: unsure-match
Improvement vs prior 2.2: offset/stepped accretion (sawmill south, kiln stepped down, north sheds), 21.3 m stack now based on the sawmill north wall, dense regular multi-pane rows on N/E/S, second dormer.
Regression check vs stage 3: added complexity is evidence-based, windows stay regular, no silhouette invention; blocks still read as a tidier chain than the photographed accretion.
Identity remains identity_held at 38.7 m/score 1.3, so footprint fit stays 2 and verdict HELD despite the geometry gain.
