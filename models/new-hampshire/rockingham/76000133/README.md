---
nrhp_ref: 76000133
name: Rundlet-May House
state: new-hampshire
county: rockingham
city: Portsmouth
address: 364 Middle St.
gers_id: 8fdeb48d-4d69-484b-9765-6f92e032ce3d
overture_version: 3
status: finished
lon: -70.7629308
lat: 43.0713267
eave_height_m: 9.4
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000133.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000133.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000133
sculpt: sculpt.py
anchor:
  lon: -70.7629308
  lat: 43.0713267
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bdbe7becd3b051c017aded3724894540d48448e1d5b051c0cc63cdc8208945407ccfedcad3b051c0cd27863f1e894540650921d6d1b051c01871a6ae21894540bdbe7becd3b051c017aded3724894540
  bbox:
  - -70.7630542
  - 43.0712356
  - -70.7628074
  - 43.0714178
publishable: true
held_reason: null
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

# 76000133 — Rundlet-May House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1806-07 three-story almost-square white clapboard house, shallow hip asphalt roof white balustrade, boxed cornice/frieze repeated on window/portico entablatures, regular 6/6 sash 1st/2nd and 3/3 3rd, black shutters/muntins, 5-bay facade central entrance vestibule over fanlight/sidelights, open portico two fluted Tuscan columns granite floor/steps, four white-painted brick end chimneys, cut-stone foundation; attached scullery/carriage shed/stable north (not in chosen footprint). Photo: SE facade + NE elevation, balustrade, tall chimneys, carriage arches right.

## Match decision

confident: top 8fdeb48d named 'Rundlet-May House Museum' score46.9 dist13.8 area201.0, square 15.2x13.4m main house; REJECTED Masonic Temple 700.8m2 across Middle St (text) and unnamed neighbor. Carriage/stable excluded - footprint is house only.
Chosen GERS `8fdeb48d-4d69-484b-9765-6f92e032ce3d` v3, score 46.9, dist 13.8 m, area 201.0 m².
Identity: confident.
Anchor = footprint ring vertex-mean (-70.762930800, 43.071326700), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs/tower per nomination (u at 50°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Materials/refinement: bands/cornices, chimneys, dormers, portico/steps,
   balustrade/lantern as documented; lettering not modelled.

Heights eave 9.4 m / total 11.2 m from nomination form/storeys and
photo proportion; no Overture height used.
Unseen elevations follow the documented rhythm; inference flagged above.

## Judge reviews

# Judge review — 76000133 Rundlet-May House
Judge agent: 19617e68-2d07-4263-b3ad-713e4eb43603
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Roof balustrade is two parallel rails, not a rectangle, and black shutters are missing; close balustrade loop and add shutters
footprintProblem: none
Almost-square 3-story white clapboard block, shallow hip, regular 5-bay facade with shrinking third-floor sash, portico on two columns and four white end chimneys match photo/text.
Window regularity and bay rhythm are clean; cornice band and granite steps present.
Detail: balustrade lacks side rails, foundation band is black accent instead of cut stone, shutters absent.
House-only named footprint correctly excludes carriage/stable; footprint fit good.
