---
nrhp_ref: 80000301
name: Hampstead Meetinghouse
state: new-hampshire
county: rockingham
city: Hampstead
address: Emerson Ave.
gers_id: 3c8b678b-2cb5-40ca-bc78-a102a1a2aade
overture_version: 2
status: finished
held_reason: null
lon: -71.17938171
lat: 42.87537822
eave_height_m: 7.0
total_height_m: 29.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000301.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000301.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000301
sculpt: sculpt.py
anchor:
  lon: -71.17938171
  lat: 42.87537822
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000007ad278d87acb51c0f80b87ef0e7045406ca521f47dcb51c02acaa5f10b704540e4ada9e27ccb51c0b9d27cdf097045403de2a1397ccb51c0ef13515d0a704540de2120ba7bcb51c025896f7209704540a4575e4d79cb51c02497a4d70b704540683c11c479cb51c04781f4030d704540e6eac72679cb51c0e73004a50d70454098a9a4a979cb51c0f2d885d50e704540eb8d5a617acb51c0173fd7080e7045407ad278d87acb51c0f80b87ef0e704540
  bbox:
  - -71.1795626
  - 42.8752883
  - -71.1792695
  - 42.8754558
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 80000301 — Hampstead Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; identity confident (exact name match). No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1749 two-story gable frame meetinghouse, originally 40x50ft, five-bay south facade, centre door; 1793 west tower 11ft square, 48ft to bell deck, arcaded octagonal belfry, ogee dome, spire +50ft, weathervane; enclosed hip-roof porch east end; 1936 two-story NW addition flush with tower; white clapboard, tall multi-pane sash, pedimented doors. Photo 1 (south facade, tower left) viewed.

## Match decision

Chosen 3c8b678b v2 score29.2 dist35.2m area242.6 name 'Hampstead Meeting House' (name-sim 0.98) - name convergence overrides distance. REJECTED nearer a8d66564 Saint Annes Church 1173.9m2 dist22.5 (wrong identity/size) and 2ecfbd11 Hampstead Town Hall 451m2 dist74.7 (wrong identity).
Anchor = footprint ring vertex-mean (-71.1793817, 42.8753782), never the NRHP point
(-71.17945222599997, 42.875769253000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted main/secondary blocks and roof forms per nomination/photos (u at 33.1°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/vents as documented; lettering not modelled.

Eave 7.0m two stories; total 29.9m = 48ft tower to bell deck + 50ft spire per nomination. Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80000301 Hampstead Meetinghouse
Judge agent: 891d1276-8edf-4126-ae13-c0c7e7f6ea33 (separate judge)
Final scores: 4/4/3/4/4 = 3.8
Verdict: PASS
Largest discrepancy: Belfry is a solid octagonal cylinder with applied arch windows; rebuild as open arcaded belfry with columns, railing, ogee dome and tall spire per photo
footprintProblem: none
Section 7/photo: two-story gable frame meetinghouse originally 40x50ft, five-bay south facade with centre door, west tower 11ft square/48ft to bell deck, arcaded octagonal belfry, ogee dome, spire +50ft, weathervane, enclosed hip-roof east porch, 1936 two-story NW addition, white clapboard and tall multi-pane sash.
South facade matches photo (five upper windows, four lower plus centre door), tower/porch/addition massing and total height follow documented dimensions, and east chimney is present.
Door pediments are plain boxes, belfry railing is front-only, and the dome is a dark cone rather than a shingled ogee cap.
Exact-name match overrides 35.2m distance; main block 14.5x12.6m is close to 50x40ft and nearer Saint Annes/Town Hall candidates were correctly rejected.
