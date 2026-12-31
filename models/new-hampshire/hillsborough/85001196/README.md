---
nrhp_ref: 85001196
name: Hillsborough County Courthouse
state: new-hampshire
county: hillsborough
city: Nashua
address: 19 Temple St.
gers_id: e370a326-22cc-4b9a-b523-62c26452e5cf
overture_version: 2
status: finished
held_reason: null
lon: -71.464381775
lat: 42.7614075
eave_height_m: 10.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001196.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001196.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001196
sculpt: sculpt.py
anchor:
  lon: -71.464381775
  lat: 42.7614075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000009a80badcbbdd51c01cbfa6bd77614540475a8528badd51c0619e3afb6f614540732d5a80b6dd51c0ef80fcb671614540a22424d2b6dd51c0e947c32973614540d36c7940b4dd51c09becfa607461454050fb52e4b5dd51c06df310d77b61454017015f1bbbdd51c00faf905e796145405361c7dabadd51c0fe012038786145409a80badcbbdd51c01cbfa6bd77614540
  bbox:
  - -71.4645912
  - 42.7612299
  - -71.4641267
  - 42.7615918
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

# 85001196 — Hillsborough County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, text+photos)

1901 two-story red brick courthouse, rock-faced granite basement, granite/cast-stone trim, rusticated corners, moulded + dentil/egg-and-dart cornices, flat roof low parapet (dome removed), north facade five bays symmetrical about projecting central entry, granite steps, pedimented entry surround, eagle pediment at second-story head, tall triple-hung windows with pediments first story; east seven bays segmental-arch first-story windows; 1946 two-story brick addition west/south rising to main first-story head, flat roof, 6/3 and 9/6 sash. Photo 1 (north facade) viewed.

## Match decision

Chosen e370a326 v2 score60.6 dist4.0 area925.3 named courthouse, L outline = main + west/south addition. Rejected 1e51155a 246m2 west fragment 14.3m.
Identity: confident: name-sim 0.98 'Hillsborough County Court House', score60.6 dist4.0m.
Anchor = primary footprint ring vertex-mean (-71.464381775, 42.761407500), never the NRHP point [-71.46463949499997, 42.76147311700004].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 18.0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses/clocks as documented; lettering not modelled.

Heights eave 10.2 m / total 11.4 m from nomination form and photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 85001196 Hillsborough County Courthouse
Judge agent: 9a88571b-4fcf-400b-b18a-a0aa1f555398
Final scores: 4/4/3/4/4 = 3.8
Verdict: PASS
Largest discrepancy: Add the rusticated corner brickwork and model the eagle pediment as a pediment, not a plain trim block above the cornice.
footprintProblem: none

Named match (name-sim 0.98, 4.0 m) with L outline correctly split into 1901 main block and lower 1946 west/south addition, flat parapet roof, no dome.
North five bays about projecting entry, east seven segmental-arch bays, granite basement, dentil cornice and entry pediment/steps all read against the photo.
Openings are regular tall triple-hung proportions; first-story pediments present.
Missing rusticated corners and a real eagle/pediment silhouette are the main feature gaps; addition fenestration is generic.
