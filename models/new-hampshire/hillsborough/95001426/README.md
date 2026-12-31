---
nrhp_ref: 95001426
name: Goffstown Public Library
state: new-hampshire
county: hillsborough
city: Goffstown
address: 2 High St.
gers_id: a407faed-fdb2-4dfa-8ae5-8655abb24e8c
overture_version: 3
status: finished
lon: -71.599978269
lat: 43.020618956
eave_height_m: 5.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001426.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001426.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001426
sculpt: sculpt.py
anchor:
  lon: -71.599978269
  lat: 43.020618956
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000007ff3870b65e651c0abed26f8a6824540d74cbed966e651c05d50df32a78245409ca73ae466e651c0403d6cd8a58245400111871167e651c0933bc7dba582454084aa871e67e651c03b10a331a4824540e3f7db4367e651c0f94e2734a4824540d7edfd5767e651c08a9fb591a18245409c035f2c67e651c0efacdd76a18245404e38054367e651c0d87047ee9f824540ea78cc4065e651c0a89086ae9f8245409763682b65e651c0e318c91ea18245409dde20b564e651c001608610a182454061f4818964e651c0c46977fea3824540d2dad9fc64e651c0a622ba0ca48245407fc575e764e651c0c9682e81a58245403d49152065e651c0b759619fa58245407ff3870b65e651c0abed26f8a6824540
  bbox:
  - -71.6000576
  - 43.0204981
  - -71.5998863
  - 43.0207275
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001426 — Goffstown Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1909 Classical Revival 1-story brick library stone trim, hip slate roof 2 corbel chimneys rear slope, granite foundation, 3-bay west facade pedimented central entrance bay projecting, granite stairs, double doors transom, Ionic columns frieze 'Memorial Library', circular window in pediment, narrow windows flanking door, paired 3-part windows flanking central bay diaper panels below, modillion cornice, N/S sides 3 bays 3-part windows, rear center projects 7 thin vertical windows.

## Match decision

confident: score 62.3, dist 2.7m, Overture name/class 'Goffstown Public Library'/library exact. Chosen GERS `a407faed-fdb2-4dfa-8ae5-8655abb24e8c` v3, score 62.3,
dist 2.7 m, area 274.2 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-71.599978269, 43.020618956), never the NRHP
point (-71.59985554099995, 43.020601604000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 90°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/dormers, porch/steps, parapets as documented; lettering not modelled.

Heights eave 5.6 m / total 8.4 m. Eave 5.6/total 8.4m: single tall story + hip roof photo proportion; no Overture height.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 95001426 Goffstown Public Library
Judge agent: separate judge (0db914d1-74fc-45a4-a69a-e93bf23dbe0f)
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Paired three-part facade/side windows read as single wide panes; split them with mullions and add diaper panels below.
footprintProblem: none
Single tall story, hip slate roof, projecting pedimented entrance bay and rear centre projection match the photos.
Three-bay facade with narrow door flankers, circular pediment window, side three-bay rhythm and seven rear windows are correct.
Ionic columns, modillion cornice, water table, granite steps and two rear-slope chimneys are all modelled.
Confident named library match at 2.7 m; plan dimensions fit the 274 m2 footprint.
