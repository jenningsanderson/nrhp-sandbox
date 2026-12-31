---
nrhp_ref: '06000741'
name: Warwas, Richard and Winnie, House
state: idaho
county: power
city: American Falls
address: 275 Polk St.
gers_id: 3c55dd14-ee06-42cd-a997-81902e34a8c5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.8538465
lat: 42.781396
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000741.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000741.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000741
sculpt: sculpt.py
anchor:
  lon: -112.8538465
  lat: 42.781396
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a54a94bda5365cc00e677e350764454069fe98d6a6365cc04644317903644540465c001aa5365cc09ad2fa5b0264454082a8fb00a4365cc062f5471806644540a54a94bda5365cc00e677e3507644540
  bbox:
  - -112.853933
  - 42.781322
  - -112.85376
  - 42.78147
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: wrong-shape
---

# 06000741 — Warwas, Richard and Winnie, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge; ML footprint larger than nomination dims; no photo image in digitized nomination. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos viewed where digitized)

27x39ft 1.5-story Craftsman bungalow, concrete basement, lap siding 1st/shingle stub-wall 2nd, hipped asphalt roof open eaves exposed rafter tails, hipped dormers all four slopes, brick chimneys west+east, full-length enclosed front porch 8x26ft facing Polk south with 3 square pillars, paired+bank of six 1/1 front, banks of four porch sides, east side two hipped bay windows, rear hipped porch. Photos PDF not digitized; photo list in Text, no photo image viewed.

## Match decision

Corrected rematch: point-in-footprint score90 dist0 area129.7m2 9.4x13.7m; nomination 27x39ft (8.2x11.9m) smaller, ML footprint likely includes porch/eaves, flagged. Original idaho-matches candidates were ~112m east (matcher scale-origin bug, see README) and rejected.
Chosen GERS `3c55dd14-ee06-42cd-a997-81902e34a8c5` v4, corrected score 90.0, dist 0.0 m,
area 129.7 m², sources Microsoft ML Buildings, Overture 2026-12-16.0.
Matcher-bug note: supplied `idaho-matches.json` distances/scores are wrong — its
`shapely.affinity.scale(..., origin=pt)` maps the NRHP point to itself, not (0,0),
so scoring was centred ~112 m east of each point and true footprints scored as
~112 m away. Candidates were re-matched correctly from the cached Overture
2026-12-16.0 footprints (`cache-tranche1-2/rematch.json`); east-shifted original
candidates were rejected with that evidence.
Anchor = footprint ring vertex-mean (-112.853846500, 42.781396000), never the NRHP point
(-112.85390681899997, 42.781395986000064).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.4×13.7 m frame at 156.5°, roof/tower
   massing per nomination (see sculpt.py stage-1 block in rounds).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 4.2 m / total 7.0 m from nomination form, stories and
photo proportion (Overture height None). Palette/texture `clapboard` per
nomination materials. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or, where not digitized, the detailed Section 7 text was used.

## Stage 5 fix (2026-12-30)
Historic 27x39 ft (8.2x11.9 m) bungalow inset centred in oversize 9.4x13.7 m ML footprint; dormers shrunk with paired sash; dark shingle stub-wall band vs lap siding; 3 square porch pillars; regular paired + bank-of-six front sash; brick-course chimney bands. No digitized photo — text-only identity cap remains.
Regression check: window regularity/bay rhythm and silhouette (roof form, spire/cross, dormers, chimneys) re-checked against nomination text/photos; no over-complication added. Held verdict and identity/footprint caps above remain honest — awaiting independent re-judge, no pass claimed. `candidate.gltf` = `rounds/stage-5.gltf`, built by clean `sculpt.py` (no arguments).

## Stage 6 fix (2026-12-30)
Paired 1/1 side sash on main block + documented porch-side banks (side walls were blank); chimneys now brick-brown with thin dark mortar coursing, not dark accent with pale bands. Cap: oversize ML footprint (129.7 m2 vs 27x39 ft) + no digitized photo — identity/footprint cap unchanged. `candidate.gltf` = `rounds/stage-6.gltf`, built by clean `sculpt.py` (no arguments), verified run. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Judge review — 06000741 Warwas, Richard and Winnie, House

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
(single isometric + four-azimuth views) and compared against nomination
Section 7 text and digitized photos in the tranche1-2 evidence cache;
rematch.json true distances/areas used for footprint fit. Regression/detail
pass: identity, window regularity/bay rhythm, and silhouette details
(spires/crosses, chimneys, dormers, signage) checked against NPS evidence.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: ML footprint 129.7 m2 / 9.4x13.7 m is well over the 27x39 ft (98 m2) nomination house, so the bungalow reads oversize despite correct hip/dormers
footprintProblem: too-big

Point-in-footprint, rematch dist 0.0 m score 90, identity secure. Hipped roof, dormers on slopes, two chimneys, enclosed front porch and east bays present; dormer boxes oversize, lap-vs-shingle stub wall not distinguished (single clapboard texture), chimneys dark accent not brick, front bank-of-six/pillar rhythm compressed. No digitized photo; judged vs Section 7. Regularity ok, silhouette hip correct.

## Independent re-judge — stage-5 (2026-12-30)
Rendered candidate.gltf (= rounds/stage-5.gltf) in four azimuths and compared against Section 7 text and digitized photos in cache-tranche1-2; regression/detail pass on identity, window regularity/bay rhythm, and silhouette details. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Hip/dormers/porch bank-of-six regular; no silhouette regression, dormers now proportionate.
Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Historic-scale inset helps, but oversize ML footprint (129.7 m2 vs 27x39 ft house) and centred placement remain; side walls blank, chimneys read dark with pale bands not brick, no digitized photo to confirm identity details
footprintProblem: too-big

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: Side sash and brick chimneys fixed, but oversize ML footprint (129.7 m2 vs 27x39 ft house) and no digitized photo cap identity/footprint
footprintProblem: other
