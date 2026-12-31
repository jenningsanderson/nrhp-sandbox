---
nrhp_ref: 100010318
name: Mont Vernon Town Hall
state: new-hampshire
county: hillsborough
city: Mont Vernon
address: 1 South Main Street
gers_id: 1086c914-fee6-4cbb-96b2-0a395770b843
overture_version: 2
status: finished
held_reason: null
lon: -71.67396339999999
lat: 42.8928766
eave_height_m: 7.0
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010318.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010318.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010318
sculpt: sculpt.py
anchor:
  lon: -71.67396339999999
  lat: 42.8928766
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003731c96d20eb51c0fddd3b6a4c7245401d531cac24eb51c0803859b44a72454082a8fb0024eb51c01d7f5825477245409c86a8c21feb51c099243bdb487245403731c96d20eb51c0fddd3b6a4c724540
  bbox:
  - -71.6741133
  - 42.8927962
  - -71.6738135
  - 42.892957
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100010318 — Mont Vernon Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Not digitized at NPS (placeholder PNG). NH DHR release: 1781-82 meetinghouse moved 1837, Greek Revival broad gable front closed pediment, bell tower, simple surrounds; two-stage tower square base with 1915 clock, octagonal belfry, dome copper roof, weathervane; central entrance 1897, double doors with 1781/Town Hall lettering (not modelled). Mapillary pano (Lanka6359, CC BY-SA) viewed: white 2-story side elevation, small belfry.

## Match decision

confident point-in-footprint: score115 dist0 area269.2 (22x12.6m), next 30m/761m2 rejected as neighbour. Anchor = footprint ring vertex-mean (-71.67396339999999, 42.8928766), never the NRHP point [-71.67396938599995, 42.89287615400008].
Primary GERS `1086c914-fee6-4cbb-96b2-0a395770b843` v2, score 115.0, dist 0.0 m, area 269.2 m².

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s)/tower/roof form per evidence (u at 15°).
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, tower/spire detail as documented; lettering not modelled.

Heights eave 7.0 m / total 15.2 m from story count and photo proportion.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — 100010318 Mont Vernon Town Hall
Judge agent: 99c0f58b-31e5-4407-a48d-296bf80c8941
Final scores: 4/3/4/4/5 = 4.00
Verdict: PASS
Largest discrepancy: Move the clock/disc from the pediment to the square tower stage and verify side bay count against photos.
footprintProblem: none
Confident point-in-footprint 22x12.6m outline; white two-storey meetinghouse massing and broad gable front match DHR description.
Two-stage tower with square base, octagonal belfry, copper-toned dome and weathervane finial is the correct silhouette.
Five-by-two side windows and entrance porch columns are plausible but unverified; central double-door entrance is documented.
Clapboard white, dark roof and green dome materials are right; foundation accent band is too green/saturated.
Regression check: no spurious dormers/chimneys; window regularity is clean.
