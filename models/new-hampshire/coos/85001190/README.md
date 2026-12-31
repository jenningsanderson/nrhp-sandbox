---
nrhp_ref: 85001190
name: Weeks Estate
state: new-hampshire
county: coos
city: Lancaster
address: NH 3
gers_id: f480af94-5bdf-4796-9624-8ac4eeaddd0b
overture_version: 1
status: finished
lon: -71.570815325
lat: 44.451612275
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001190.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001190.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001190
sculpt: sculpt.py
anchor:
  lon: -71.570815325
  lat: 44.451612275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000128b732f8be451c060ae450bd039464060b58d9a8ae451c0c2244b9ccb3946409e9d674785e451c0320807d6cc3946402d1098e285e451c06b56c73bd1394640128b732f8be451c060ae450bd0394640
  bbox:
  - -71.5709952
  - 44.4515262
  - -71.5706347
  - 44.4516978
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 62cf5d5f-4370-4086-85ad-2a82b2210c73
  judge_agent: 666637e7-2c6d-45e4-990a-145782ca0a8a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001190 — Weeks Estate

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (finalize sets); awaiting independent judge. No judge scores claimed.
Identity: confident (exact dims+name, 26.7m point offset).

## Evidence (Section 7 read; Photos PDF viewed)

Weeks Estate lodge 1912: rectangular ~48x88ft 2-story, clipped-gable red terra-cotta tile roof exposed rafter feet, stucco walls half-timber gable decoration, large fieldstone chimneys east+west ends, fieldstone terrace retaining walls, symmetrical south front central stone-column portico+balustraded deck, picture windows in half-timber enframements with undulating eaves, west 2-story porch stone+wood columns, north irregular fenestration + central 3-window bank, east 1-story wing/porch with deck. South front photo viewed (snow). Tower/garage/cottage are separate complex buildings, not modelled.

## Match decision

Chosen f480af94 'Summit Lodge' dist26.7m area400.6, 26.2x15.2m = nomination 88x48ft (26.8x14.6m) exact-size + lodge name convergence on Mt Prospect summit; score low only from point offset. REJECT f7e4cfe7 144.5m2 SE ancillary. Confident identity, distance flagged.
Chosen GERS `f480af94-5bdf-4796-9624-8ac4eeaddd0b` v1, score 13.3, dist 26.7 m,
area 400.6 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-71.570815325, 44.451612275), never the NRHP point
(-71.57033022899998, 44.45146818200004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 9°,
   26.5×15.2 m frame), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/pinnacles as
   documented; lettering not modelled.

Heights eave 7.0 m / total 10.2 m from nomination form and
photo proportion (see sculpt.py docstring). Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 85001190 Weeks Estate
Judge agent: separate judge 666637e7-2c6d-45e4-990a-145782ca0a8a
Final scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Roof is a plain hip, not the clipped-gable terra-cotta roof, and west porch is solid-walled; clip the gables and open the porch.
footprintProblem: none

'Summit Lodge' 26.2x15.2m matches 88x48ft nomination dims exactly; identity confident despite 26.7m point offset.
Symmetrical south front with central stone portico/balustraded deck, picture windows and half-timber enframements matches the snow photo.
Large fieldstone end chimneys, stucco/red tile palette and terrace base are right; exposed rafter feet and undulating eaves are missing.
East one-story wing/deck and north irregular fenestration are approximated; tower/garage/cottage correctly excluded.
