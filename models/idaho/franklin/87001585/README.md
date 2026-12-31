---
nrhp_ref: '87001585'
name: Franklin County Courthouse
state: idaho
county: franklin
city: Preston
address: 39 W. Oneida
gers_id: 0449e750-4b70-44f2-b06c-01510411a665
overture_version: 1
status: finished
held_reason: null
lon: -111.87819705
lat: 42.095934167
eave_height_m: 11.0
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001585.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001585.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001585
sculpt: sculpt.py
anchor:
  lon: -111.87819705
  lat: 42.095934167
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000647b88a130f85bc0e3fc4d28440c45404018d3a730f85bc0649bafed480c45400428fc0832f85bc0109d54ea480c45402286c20c32f85bc04ac33a9f4b0c4540ce226f1434f85bc039865b994b0c4540b0c4a81034f85bc03ac0dda3480c454050cd40c035f85bc0bd42d59e480c4540264e93be35f85bc0a6907582470c454066c11fd937f85bc09453967c470c4540496359d537f85bc0070143a0440c4540737511f035f85bc0847e4ba5440c4540deb53aef35f85bc06c843419440c4540647b88a130f85bc0e3fc4d28440c4540
  bbox:
  - -111.8784087
  - 42.0958282
  - -111.8779682
  - 42.0960578
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001585 — Franklin County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1939 WPA Art Deco courthouse, detached rectangular plan on raised basement, three stories, concrete with white paint/sand veneer, flat roof, front (south) eleven bays: centered entrance flanked by five window bays each side, wider corner bays with windows behind concrete grillwork, multi-light industrial steel sash separated by fluted outset concrete pilasters, inset third story with several round windows, grand concrete steps from both sides to landing then wide steps to single front door. Photo 1 (south front) viewed.

## Match decision

Chosen 0449e750 named 'Franklin County Sheriff' (courthouse/sheriff complex), corrected score 54.2, dist 3.2 m, area 604.2 m2, 36.4x25.4 m incl. north-east wing; margin over next candidate (19.4).
Chosen GERS `0449e750-4b70-44f2-b06c-01510411a665` v1, corrected score 54.2, dist 3.2 m,
area 604.2 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-111.87819705, 42.095934167), never the NRHP point
(-111.87797490199995, 42.09580138900003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u=east, v=north),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 11.0 m / total 13.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps: Grillwork, fluting and lettering not modelled; north wing openings follow front rhythm; inset third story approximated.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Awaiting independent judge. No judge scores claimed.
