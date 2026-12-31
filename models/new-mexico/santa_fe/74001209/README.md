---
nrhp_ref: '74001209'
name: Tully, Pinckney R., House
state: new-mexico
county: santa_fe
city: Santa Fe
address: 136 Grant Ave.
gers_id: daa5d705-bd57-4645-a113-7bcf78a5d015
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.94099453
lat: 35.68950371
eave_height_m: 3.6
total_height_m: 4.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001209.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001209.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001209
sculpt: sculpt.py
anchor:
  lon: -105.94099453
  lat: 35.68950371
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000000c8a8b48397c5ac078d6c97443d84140b235b6323c7c5ac049522d7d43d841402fb3be373c7c5ac008c5fb1642d84140dd8f25bd397c5ac07305251642d841407121ea99397c5ac00e886b1041d841400c87ef0e3a7c5ac0ebdf9ae040d841406b4a0dc8397c5ac0b6d210fa3ed8414018c27b58397c5ac0867c86263fd84140c5c32055397c5ac0d447e00f3fd84140c703dbd2347c5ac0a375543541d841409d3c7661357c5ac07eef254344d84140c5ac1743397c5ac07361495e42d841400c8a8b48397c5ac078d6c97443d84140
  bbox:
  - -105.9411754
  - 35.6894219
  - -105.9407241
  - 35.6895832
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e9be8b75-086b-42ac-ab6c-a287817346c0
  judge_agent: 696f6252-8bdd-412f-83d4-dec6f5e10dc1
  fix_agent: 105b80d8-cdd9-4d90-83ba-623cb178a594
  rejudge_agent: eb4125ef-ae89-4850-a918-242b3d39165e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74001209 — Tully, Pinckney R., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1851 one-story adobe Tully House, originally nine rooms (four north, two south, three-room NW extension), 1884 bay-window room at SE making main house rectangular, east front portal and covered south entry added then, vigas, differing floor levels, 2ft adobe walls, large wood-panel window frames, fireplaces. Photos: long low stucco house behind trees, columned east portal, bay at SE, picket fence in early view.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `daa5d705-bd57-4645-a113-7bcf78a5d015` v3, score 18.2, dist 101.1 m,
area 371.1 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name 'Pinckney R. Tully House'.
REASSIGNED: top candidate (score 90 point-in) is the 3151m2 Santa Fe County Administration Complex, rejected as wrong building; candidate 3 named 'Pinckney R. Tully House' (371m2, 101m from erroneous NRHP point, across Grant Ave from Bergere House) chosen by exact name + house scale. Outline includes a spike toward Grant Ave; modelled main rectangle + NW extension only.
Anchor = footprint ring vertex-mean (-105.94099453, 35.68950371), never the NRHP point
(-105.94057751499997, 35.69057814300004).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at 16.2°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 3.6 m / total 4.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

East portal deepened (posts at u=4.4 with corbels/beam, full roof slab), SE bay-window room added as a three-face prism with large wood-framed windows, parapet bands, vigas, larger east windows.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

Portal extended full east facade and around south entry, room-division pilasters and larger regular openings on wall planes, flat parapets panelized, wall baseColorFactor. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 74001209 Tully, Pinckney R., House (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`74001209-render.png`, 4 azimuths; combined sheet `74001209-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 2.5/2/2/3/2.5 = 2.40
Verdict: HELD
Largest discrepancy: long east portal is reduced to a small canopy on two posts and the SE bay/rectangular nine-room adobe plan is not readable
footprintProblem: reassigned-spike

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Low adobe massing is broadly right, but photo viewpoint shows a columned portal and bay window that the model barely expresses; few openings, no vigas or large wood-panel frames.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: reassigned-spike) -->
footprintProblem: merged

## Re-judge (stage 5)
East portal deepened with posts/beam and SE three-face bay added (az90), but pyramidal roof caps dominate the low adobe, portal covers only part of facade, openings few and X-distorted.
Re-judge scores: 2.5/2/2.5/3/2.5 = 2.50
Verdict: HELD
Largest discrepancy: long east portal still partial and nine-room rectangular plan not readable under pyramidal caps
footprintProblem: merged

## Re-judge (stage 6)
Full-length east portal with posts and SE bay now read (az0/90) under flat parapets; plan remains a near-square merged mass rather than readable nine-room rectangle and openings are few and X-distorted. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 3/2.5/3/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: merged near-square plan still swallows the nine-room rectangular house
footprintProblem: merged
