---
nrhp_ref: '84003063'
name: Young, Brigham J., House
state: new-mexico
county: taos
city: Red River
address: Main St.
gers_id: f52fca82-495a-4b0e-9f61-2359eda362ca
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.4005263
lat: 36.7061274
eave_height_m: 3.4
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003063
sculpt: sculpt.py
anchor:
  lon: -105.4005263
  lat: 36.7061274
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000c4ae9234a4595ac0f2a3d068615a424093dfa293a5595ac0a00d0a945e5a424006d26aeda2595ac02b734e475b5a424031ea5a7b9f595ac05d267964625a4240ded15a2ca0595ac0af384140635a4240fc1bb4579f595ac0555dd1f7645a4240241cc418a2595ac077274465685a42407dd4ba68a3595ac03d015eb0655a4240542d33b6a1595ac03e4f4d93635a4240e2e1e24da3595ac01cb3ec49605a4240c4ae9234a4595ac0f2a3d068615a4240
  bbox:
  - -105.400731
  - 36.7059106
  - -105.4003505
  - 36.7063109
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8d9336c-c46a-4b8b-ba4c-eb2857c5f2fd
  judge_agent: a20b998c-6845-4f84-9089-d4cd2f2710fb
  fix_agent: 645ee873-8826-447a-8a6e-b7408728e9c0
  rejudge_agent: 3bef84d5-fae2-4d57-b961-cc1fa3110749
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003063 — Young, Brigham J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Brigham J. Young House: one-story rectangular brick house 25ft fronting Main St x 36ft deep, front-gabled corrugated metal roof, segmental-arched openings, three front doors, two rear doors, wooden porch overhangs front/rear c.5ft on logs, two chimneys serving six corner fireplaces, only brick building in Red River. Photo viewed: looking NE from Main St, brick gable front.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `f52fca82-495a-4b0e-9f61-2359eda362ca` v2, score 36.6, dist 3.4 m,
area 652.5 m², name None, evidence ['dist 3.4m'].
Duplicate-point split (see 84003059): top candidate score36.6 dist3.4m area652.5m2 south/Main St merged block - contains Young House among later additions; house plan 7.6x11m is much smaller than footprint. Provisional/merged, modelled at footprint scale with brick gable form; verify sub-footprint.
Anchor = footprint ring vertex-mean (-105.4005263, 36.7061274), never the NRHP point
(-105.40058482999996, 36.70629128600007).
Footprint problem: merged Main St block, house not separable in footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 37.97×23.76 m plan on footprint axes
   (u at 232.8°, front at +v), gable_v roof, eave 3.4 m / total 5.9 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 3.4 m / total 5.9 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

White-painted brick (was red-brown) house at documented 25x36ft with front gable, three segmental-arch front doors, porch overhang on log posts, two chimneys, stepped above lower merged Main St block volumes. Remaining: house position within merged block inferred.

## Stage 6 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Merged Main St block split and demoted low so the documented 25x36ft white-painted brick house (brick texture, explicit baseColorFactor) stands dominant with front gable, three enlarged segmental-arch front doors on the front face, porch on log posts, side windows and two rear doors proud on the walls, two chimneys. House position within the merged block is inferred placement, not documented fact. Remaining: merged footprint.
