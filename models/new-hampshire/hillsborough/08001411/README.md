---
nrhp_ref: 08001411
name: Union Chapel
state: new-hampshire
county: hillsborough
city: Hillsborough
address: 220 Sawmill Rd.
gers_id: 13e4bdbd-893a-49a8-89dd-6d5d641e9d1a
overture_version: 4
status: finished
held_reason: null
lon: -71.94383450000001
lat: 43.1126735
eave_height_m: 5.5
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001411.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001411.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001411
sculpt: sculpt.py
anchor:
  lon: -71.94383450000001
  lat: 43.1126735
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000030bdfdb968fc51c0804754a86e8e454030bdfdb968fc51c0b8585183698e4540e36da5d766fc51c0b8585183698e4540e36da5d766fc51c0804754a86e8e454030bdfdb968fc51c0804754a86e8e4540
  bbox:
  - -71.943892
  - 43.112595
  - -71.943777
  - 43.112752
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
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

# 08001411 — Union Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

NPS Text (photos embedded, viewed): 1886-87 wood-frame gable-front 48x27ft Stick/Queen Anne chapel, granite foundation, basement exposed sides/rear, asphalt roof, finial at front ridge, brick rear chimney, clapboard, vergeboard front eave, windows grouped in threes with bracketed sills/shed roofs, 9x9ft tower NW corner with hip-roof open belfry, louvered openings, pent roof, finial/weathervane.

## Match decision

confident: score34.0 dist6.0 area160.6 (9.3x17.4m vs 27x48ft+tower), next candidate 259m. Anchor = footprint ring vertex-mean (-71.94383450000001, 43.1126735), never the NRHP point [-71.94370291599995, 43.11275052900004].
Primary GERS `13e4bdbd-893a-49a8-89dd-6d5d641e9d1a` v4, score 34.0, dist 6.0 m, area 160.6 m².

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s)/tower/roof form per evidence (u at 0°).
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, tower/spire detail as documented; lettering not modelled.

Heights eave 5.5 m / total 13.5 m from story count and photo proportion.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — 08001411 Union Chapel
Judge agent: separate judge
Final scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: Add shed roofs/bracketed sills over grouped windows and make exposed basement granite-gray instead of brown accent.
footprintProblem: none
Gable-front chapel with NW corner tower, open belfry and pyramid hip roof matches 48x27 ft form and NPS photos; finial and rear chimney present.
Front and side windows grouped in threes with correct regularity, tower door and basement windows present; grouped-window shed roofs missing.
Vergeboard brackets, belfry columns/trim, pent/hip tower roof and finial modeled; louvered belfry detail simplified to open columns.
White clapboard texture and dark asphalt roof correct; brown basement band misreads granite foundation.
Footprint 9.3x17.4 m converges with 27x48 ft plus tower and next candidate 259 m away; footprintProblem none.
