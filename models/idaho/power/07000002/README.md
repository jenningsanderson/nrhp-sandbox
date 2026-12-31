---
nrhp_ref: '07000002'
name: Sparks, Walter, House
state: idaho
county: power
city: American Falls
address: 408 Roosevelt St.
gers_id: 630410cf-ecad-4907-b67c-2f52aa0d9894
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.8503145
lat: 42.78182925
eave_height_m: 4.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000002.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000002.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000002
sculpt: sculpt.py
anchor:
  lon: -112.8503145
  lat: 42.78182925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005f0d501a6a365cc0ae47e17a14644540f22213f06b365cc0b9c1508715644540e65ab4006d365cc0cdc82077116445405245f12a6b365cc092ca1473106445405f0d501a6a365cc0ae47e17a14644540
  bbox:
  - -112.850403
  - 42.781752
  - -112.850226
  - 42.781907
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: wrong-shape
---

# 07000002 — Sparks, Walter, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge; ML width wider than nomination 25ft. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos viewed where digitized)

25x34ft 1.5-story Craftsman bungalow, full-width inset front porch 8x25ft facing Roosevelt north, rear gabled porch addition 7.3x14ft, clapboard, intersecting gable asphalt roof exposed rafter tails rakish verge boards, gabled front dormer paired 4/4, brick chimney west, closed-rail porch 4 square pillars on brick piers, triple windows flanking door. Historic photos in Text viewed (1911/1925).

## Match decision

Corrected rematch score39.5 dist0.5m area143.4m2 9.8x14.7m, margin over 23.6m candidate; nomination width 25ft (7.6m) narrower than ML width, depth incl porches fits, flagged. Original candidates ~112m east rejected (matcher bug).
Chosen GERS `630410cf-ecad-4907-b67c-2f52aa0d9894` v4, corrected score 39.5, dist 0.5 m,
area 143.4 m², sources Microsoft ML Buildings, Overture 2026-12-16.0.
Matcher-bug note: supplied `idaho-matches.json` distances/scores are wrong — its
`shapely.affinity.scale(..., origin=pt)` maps the NRHP point to itself, not (0,0),
so scoring was centred ~112 m east of each point and true footprints scored as
~112 m away. Candidates were re-matched correctly from the cached Overture
2026-12-16.0 footprints (`cache-tranche1-2/rematch.json`); east-shifted original
candidates were rejected with that evidence.
Anchor = footprint ring vertex-mean (-112.850314500, 42.781829250), never the NRHP point
(-112.85039738599994, 42.781776953000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.8×14.7 m frame at -21°, roof/tower
   massing per nomination (see sculpt.py stage-1 block in rounds).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 4.0 m / total 7.2 m from nomination form, stories and
photo proportion (Overture height 3.987703561782837). Palette/texture `clapboard` per
nomination materials. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or, where not digitized, the detailed Section 7 text was used.

## Stage 5 fix (2026-12-30)
Historic 25 ft width inset (7.6 m, depth incl. porches 13.2 m) in 9.8x14.7 m ML footprint; triple front windows separated into equal sash flanking door; paired dormer sash; square porch pillars on brick piers.
Regression check: window regularity/bay rhythm and silhouette (roof form, spire/cross, dormers, chimneys) re-checked against nomination text/photos; no over-complication added. Held verdict and identity/footprint caps above remain honest — awaiting independent re-judge, no pass claimed. `candidate.gltf` = `rounds/stage-5.gltf`, built by clean `sculpt.py` (no arguments).

## Stage 6 fix (2026-12-30)
Regular side sash on main block (sides blank), removed upper sash floating in roof slopes, cross-gable ridge lowered and eaves tightened so roof mass reads less oversize, brick chimney. Cap: ML width/area exceeds 25x34 ft nomination despite historic inset. `candidate.gltf` = `rounds/stage-6.gltf`, built by clean `sculpt.py` (no arguments), verified run. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Judge review — 07000002 Sparks, Walter, House

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
(single isometric + four-azimuth views) and compared against nomination
Section 7 text and digitized photos in the tranche1-2 evidence cache;
rematch.json true distances/areas used for footprint fit. Regression/detail
pass: identity, window regularity/bay rhythm, and silhouette details
(spires/crosses, chimneys, dormers, signage) checked against NPS evidence.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/2/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: ML width/area (9.8 m, 143.4 m2) far exceeds 25x34 ft nomination width, and triple front windows collapse into one oversize dark panel
footprintProblem: too-big

Rematch dist 0.5 m score 39.5, nearest by margin, identity probable. Intersecting gables, front dormer, inset porch pillars, rear gabled addition and chimney present; side walls largely blank, paired dormer/triple windows merged irregularly, porch pillars too thin. Historic photos distant; Section 7 governs.

## Independent re-judge — stage-5 (2026-12-30)
Rendered candidate.gltf (= rounds/stage-5.gltf) in four azimuths and compared against Section 7 text and digitized photos in cache-tranche1-2; regression/detail pass on identity, window regularity/bay rhythm, and silhouette details. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Triple front sash now separated, paired dormer and square porch pillars on piers read correctly; no over-complication.
Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: ML width/area (9.8 m, 143.4 m2) still exceeds 25x34 ft nomination despite inset; side elevations largely blank and roof mass oversize
footprintProblem: too-big

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3/3.5/3/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: Side sash added and roof tightened, but ML width/area still exceeds 25x34 ft nomination and cross-gable roof mass remains oversize/jumbled
footprintProblem: other
