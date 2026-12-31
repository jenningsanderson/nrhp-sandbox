---
nrhp_ref: 85001308
name: Backside Inn
state: new-hampshire
county: sullivan
city: Goshen
address: Brook Rd.
gers_id: 2dc1280d-bf47-42ee-aab8-8276900f3294
overture_version: 2
status: finished
lon: -72.11392611666666
lat: 43.313154483333335
eave_height_m: 5.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001308.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001308.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001308
sculpt: sculpt.py
anchor:
  lon: -72.11392611666666
  lat: 43.313154483333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005e995c31480752c04a88a87812a84540d5592db0470752c06bc2ac0617a845400f0a4ad14a0752c08993a06417a84540519db3aa4a0752c0b31886d915a8454079ce71c94c0752c0d1e9793716a845407f74a03d4d0752c0cca843b813a845405e995c31480752c04a88a87812a84540
  bbox:
  - -72.1140894
  - 43.3130637
  - -72.1137505
  - 43.3132139
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 1e897fb9-cf34-4ff7-bda3-e7da043dc180
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001308 — Backside Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Original kneewall 1.5-story plank house ~34x21ft, 5 bays x 3 bays, clapboard, granite foundation, 2/2 sash plain surrounds louvered blinds, entry sidelights + transom panels; east side wing (former kitchen/woodshed/porch) with enclosed porch and 1950s/60s second story, off-centre entry; gable dormers front main block, rear dormers earlier. Photo 1 viewed (south): white clapboard, main block left with dormers, 2-story east wing right with full-width glass enclosed porch, dark shutters/roof.

## Match decision

Chosen GERS `2dc1280d-bf47-42ee-aab8-8276900f3294` v2, score 38.9, dist 1.1 m,
area 308.0 m², sources OpenStreetMap, Microsoft ML Buildings. confident: score 38.9, 1.1m, 308.0m2 OSM+ML house; outline merges main block + east wing/enclosed porch, so internal split is approximate. Rejected 22.9m/323.1m2 house SE and 28.8m neighbour.
Anchor = footprint ring vertex-mean (-72.11392611666666, 43.313154483333335), never the NRHP point
(-72.11375120099996, 43.313136737000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.4×13.0 m frame (u at -9.6°),
   blocks/roofs per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tablets/plaques as
   documented; lettering not modelled.

Heights eave 5.2 m / total 7.6 m. Main eave 3.7m/ridge 6.6m, wing eave 5.2m/total 7.6m (chimney) from 1.5-story 34x21ft form + Photo 1.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

5. Fix round (stage-5, after HELD judge verdict): lowered/flattened the east-wing hip roof (top 6.3->5.85 m, wider inset) to the photo's low profile, added dark louvered shutters to all main-block front/rear windows, entry sidelights beside the transom, and darkened the granite foundation band. Porch bay rhythm unchanged.

## Judge reviews

# Judge review — 85001308 Backside Inn
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Lower/flatten the east wing roof to the photo's low profile and add dark shutters to the main block.
footprintProblem: merged

Kneewall main block with front/rear dormers, 5-bay front, two-storey east wing and full-width glass enclosed porch match Photo 1 composition.
Nine glass porch bays and upper wing windows present; white clapboard/dark roof correct.
East wing hip roof is too prominent; main-block shutters and entry sidelight/transom detail missing.
Merged outline internal split is approximate; identity itself confident at 1.1 m.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Merged outline internal main/wing split approximate; east wing end remains sparsely fenestrated.
footprintProblem: merged
East-wing hip lowered/flattened to photo profile, dark louvered shutters on main block, entry sidelights and darkened granite foundation added.
Nine-bay glass porch and dormer rhythm unchanged, no regression. Improvement 3.20→3.60.
