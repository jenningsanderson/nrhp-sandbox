---
nrhp_ref: '96001474'
name: Jones, Edward L., House
state: arizona
county: maricopa
city: Paradise Valley
address: 5555 N. Casa Blanca Dr.
gers_id: 50b70b40-8997-4af5-8d9d-cfb742b5e7f6
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.938568575
lat: 33.51766105
eave_height_m: 6.1
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001474.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001474.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001474
sculpt: sculpt.py
anchor:
  lon: -111.938568575
  lat: 33.51766105
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000454772f90ffc5bc03cd285fd43c2404032fe220d13fc5bc0d7964bf443c24040a95f330a13fc5bc07f57ba7141c240408708eef60ffc5bc0e492f47a41c24040454772f90ffc5bc03cd285fd43c24040
  bbox:
  - -111.9386628
  - 33.5176222
  - -111.9384744
  - 33.5176999
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96001474 — Jones, Edward L., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1932 two-story adobe Pueblo/Monterrey Revival, ~2400 sq ft, narrow jogged string of rooms, central two-story block with flat and tiled gable roofs, three one-story wings with parapeted sleeping porches, colored stuccoed adobe walls originally light red, shallow multi-colored tile roof, exposed vigas/trellises, wood casement windows, dove cote with tiled gable at south sleeping porch, chimneys with arched openings and gabled tile caps, two fireplaces. Photo 1 west front viewed; photo 2 interior.

## Match decision

Chosen nearest candidate score 21.4, dist 18.6m, area 147.6m2, height 4.4m; margin 17.3 over 1486.7m2 merged sprawl to south (rejected, far larger than 2400sqft house) and jogged 239.8m2 candidate at 37.8m. identity_held: score<34 and footprint long axis E-W contradicts documented N-S axis; modelled documented central-block/wings form on footprint axes, bbox inside footprint.
Chosen GERS `50b70b40-8997-4af5-8d9d-cfb742b5e7f6` v5, score 21.4, dist 18.6 m,
area 147.6 m², sources OpenStreetMap, USGS Lidar.
Anchor = footprint ring vertex-mean (-111.938568575, 33.51766105), never the NRHP point
(-111.93883612999997, 33.51753923000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   every range roofed (gable/hip/shed/flat-parapet as documented, valleys at junctions).
2. Openings/features: dense strip-panel openings (≤1.1 m wide) on modelled outer
   walls only, doors/porches/balcony/breezeway as documented; accent is dark glass only.
3. Refinement: parapets, vigas/trellis/pilasters, chimneys capped within total height,
   pale flat-roof insets; terracotta only where documented.

Heights eave 6.1 m / total 7.3 m. WALL [0.88, 0.76, 0.66, 1], ROOF [0.62, 0.36, 0.24, 1],
texture stucco; write_model stage=3 with texture/wall-color from stage 3.
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 96001474 Jones, Edward L., House

Independent judge (did not sculpt). Evidence: cache-az8-14 nomination Text Section 7 + Photos (west front; interior), README/sculpt.py palette WALL [0.88,0.76,0.66] stucco / ROOF [0.62,0.36,0.24], candidate.gltf render. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass mean>=3.5, none<3, footprint>=3. Identity cap applied: identity_held match caps footprint at 2.

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: identity/axis — chosen footprint (score 21.4, 18.6 m) is E-W while nomination plan is a narrow jogged N-S string; model also reads as a compact block with an oversized hip-like tile roof rather than central block with flat + shallow tiled gable roofs and three parapeted one-story wings
footprintProblem: wrong-building

## Critique
Central two-story mass, flat parapeted wing roofs, dove cote with tile cap, vigas/trellis tokens and chimneys are present. But openings are oversized dark X-braced panels, far larger/denser than wood casements in Photo 1; sleeping porches are not legible as porches; chimney arched openings/gabled tile caps are token. Pale peach stucco is defensible vs photo but loses documented originally light-red colored stucco; terracotta roof color is right, roof form/volume is not shallow.

## Regression / detail check
Openings regular but overscaled and overlapping in rhythm; silhouette roof too dominant, dove cote present (pyramid cap vs tiled gable), vigas tiny, no signage/dormers expected. No stage comparison beyond stage-3 candidate; complexity is in window panels, not evidenced features.

## Re-judge (stage-5, separate re-judge)
Candidate hash verified equal to rounds/stage-5.gltf (md5 6d5163a3bbf603a2e7b0b0a2f1b01862); no rebuild needed. Compared stage-5 render vs cache-az8-14 Section 7/photos and vs stage-3. Identity cap retained: identity_held footprint (score 21.4, 18.6 m, E-W vs documented narrow jogged N-S string) caps footprint fit at 2; fix did not change footprint/identity.
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: identity/axis remains — model is rooted in an E-W rectangular footprint contradicting the documented N-S jogged plan, and the central tile roof still reads as an oversized hip-like mass rather than flat + shallow tiled gable roofs over a central block with three parapeted one-story wings
footprintProblem: wrong-building
Critique: Stage-5 improves on stage-3: wing roofs are now flat with raised sleeping-porch parapets, casements are narrower paired units, and wall color moved toward documented light-red stucco. But openings remain tall dark X-braced panels denser/larger than the sparse wood casements in the west-front photo, sleeping porches still do not read as porches, dove cote/chimney arched openings and gabled tile caps are tokens, and vigas/trellis are barely legible.
Regression/detail: No complexity regression vs stage-3 — window pairs are more regular and smaller, roof/parapet simplification is evidence-based; silhouette still roof-dominant, dove cote cap present, no dormers/signage expected.
