---
nrhp_ref: '88001554'
name: Graham Gymnasium
state: new-mexico
county: grant
city: Silver City
address: Florida St., WNMU
gers_id: 19d42c5c-9b77-4914-b659-63353a82b70c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.28404747
lat: 32.77683098
eave_height_m: 7.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001554.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001554.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001554
sculpt: sculpt.py
anchor:
  lon: -108.28404747
  lat: 32.77683098
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000ee4dc23b2f125bc065074b2b746340409af0a6b62f125bc0f964c57075634040167f805a31125bc007bd923f73634040db21b4d430125bc08acff819726340403a2aedc330125bc037a38bf2716340402a0deb7c2e125bc0dac69fa86c6340405a4f08782d125bc035eac6606a63404007239b502d125bc06a172e066a634040b9e4130d2d125bc0707841446a63404096534cef2c125bc02928a0e469634040ba185ea42b125bc05ed905836b634040d2d3916d2a125bc0b6d617096d634040a366fe872a125bc0bc372b476d634040f61f3e552a125bc0dada0c816d6340403ca98a042e125bc0d618198975634040ee4dc23b2f125bc065074b2b74634040
  bbox:
  - -108.2842623
  - 32.7766691
  - -108.2838338
  - 32.7770244
publishable: false
footprint_problem: offset
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 3e10ccee-84ea-462e-986a-42dae35389a1
  judge_agent: 43767178-df9f-46dc-a645-718aabb5d57d
  fix_agent: de5f8c54-b681-4870-940f-44446a57b842
  rejudge_agent: caa30722-e00b-4d2f-969c-18a4a5f50339
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001554 — Graham Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1936 painted brick modified Mission Revival gymnasium, gabled asphalt roof pedimented parapets both ends, front 4/2 hopper windows iron gratings, side metal casements 25 lites, front/back double doors flanked by single doors in recessed arches multilite transoms, ornamental brick cornice, raised Zia symbol above front entry (disc, lettering/symbol simplified), rectangular, 1977-78 PE complex addition north/west not modelled. Photo SE facade viewed.
Nomination availability: Text PDF fetched/read; Photos PDF fetched/viewed (cache-nm9).

## Match decision

Chosen GERS `19d42c5c-9b77-4914-b659-63353a82b70c` v1, score 25.0, dist 142.7 m,
area 766.1 m², sources OpenStreetMap, Overture name Graham Gymnasium.
Exact name match 142.7m from NRHP point (campus point offset); name identity overrides distance, nearest large PE complex footprint rejected as 1977 addition.
Anchor = footprint ring vertex-mean (-108.28404747, 32.77683098), never the NRHP point
(-108.28567112599995, 32.776728485000035).
Footprint problem: NRHP point offset 142m; footprint may include junction with PE complex.

## Model / stages / palette / heights

1. Massing: footprint-rooted 20×34 m main block on footprint axes
   (u at 45°, front at +v), roof gable_v, plus documented wings where present.
2. Openings/features: 3 front bays, 7 side bays, 1 floor(s), arch openings, entry per evidence.
3. Refinement: documented porch/balcony/parapet/dormer/chimney/band features in sculpt.py; lettering not modelled.

Heights eave 7.8 m / total 10.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 (fix round, awaiting re-judge)

Pedimented stepped parapets added at both gable ends; recessed entrance arches with central double door flanked by single doors; raised Zia disc with rays; side casements grouped rectangular, front grated windows added.
Candidate = stage-5 (`rounds/stage-5.gltf`); FOOTPRINTS/anchor unchanged. No new scores claimed.

## Stage 6 (second fix round, awaiting re-judge)

Full triangular gable pediments with Mission shoulders and cap replace low stepped parapet; Zia disc/rays enlarged; front grated windows enlarged.
Material fix: wall colour now carried as explicit glTF `baseColorFactor` in the evidence colour over a light texture pattern (was texture-only, rendered pale).
Candidate = stage-6 (`rounds/stage-6.gltf`); FOOTPRINTS/anchor/GERS unchanged. No new scores claimed.
