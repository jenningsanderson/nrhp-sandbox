---
nrhp_ref: 524704
name: Hall, Charles S., House
state: new-hampshire
county: merrimack
city: Epsom
address: 1740 Dover Rd.
gers_id: 4da9c1ce-4cf4-4fdc-aff4-5027d274a555
overture_version: 2
status: held
lon: -71.3462386
lat: 43.2256468
eave_height_m: 3.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000640.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000640.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000640
sculpt: sculpt.py
anchor:
  lon: -71.3462386
  lat: 43.2256468
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000968796862bd651c092369f84e39c45405bb164332cd651c0d3533fcae39c4540bf76d5a82cd651c06f0ad05be19c4540224f37f526d651c0356e2013df9c454004954ca926d651c046a5c7a5e09c454064134f2c26d651c063be7273e09c4540d52a55fd25d651c07b42c06be19c454022ab5b3d27d651c06fc218ece19c4540b625170827d651c0c735f405e39c4540e424de4b2bd651c044dbd6bbe49c4540968796862bd651c092369f84e39c4540
  bbox:
  - -71.3464758
  - 43.2255577
  - -71.3460687
  - 43.2257304
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 82f003b5-58c0-47ff-8a6a-9da2d04a24b0
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000640 — Hall, Charles S., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held awaiting independent judge; no judge scores claimed.
Identity: confident (point-in-footprint, merged assemblage).

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

c.1890 Second Empire/Queen Anne: square-plan one-story main block with mansard roof (patterned shingle lower slope, asphalt upper hip, dentils, two flat-roof dormers on each of three sides, interior brick stove chimneys east/west upper slopes), bay windows front+east, east entry with stickwork porch connecting square gazebo porch NE corner (pyramidal roof), one-story north ell metal gable + east stickwork porch, rear west kitchen ell + summer kitchen, 1.5-level carriage barn west end gable-front two sections, hip cross wing west, ventilator with hip roof/finial, imbricated shingle gable. Clapboard, granite foundation, 2/2 sash. Photo viewed (south: barn left, ells centre, mansard main right).

## Match decision

Chosen GERS `4da9c1ce-4cf4-4fdc-aff4-5027d274a555` v2, score 90.0, dist 0.0 m,
area 349.2 m², sources OpenStreetMap, Microsoft ML Buildings.
Confident: top 4da9c1ce score90 point-in-footprint dist0, 349.2m2 merged connected assemblage (main+ells+barn) 31.8m long; modelled subdivided within footprint. Shed 19bed016 north rejected as noncontributing shed.
Anchor = footprint ring vertex-mean (-71.3462386, 43.2256468), never the NRHP point
(-71.34619511199998, 43.22562501900006).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at -15.3°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/sign/semaphore as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): removed invented south stickwork porch; added projecting front bay glazed 3 sides, NE open gazebo porch (deck, columns, rails, pyramidal roof) with east stickwork porch link, two north + two east mansard dormers (two per three sides), patterned-shingle lower mansard in accent material.

Heights eave 3.6 m / total 7.6 m. Main eave 3.6m/mansard total 7.6m, barn ridge 7.8m, from one-story mansard + 1.5-level barn form and photo proportion.
Unseen elevations follow the documented rhythm; merged-footprint subdivisions
and assumptive identity are flagged above. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 02000640 Hall, Charles S., House
Judge agent: separate judge (session 0495193e-2956-499a-8070-784d2540f5b3)
Scores: M/O/F/Mat/FP = 3/3/2/3/3 = 2.80
Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Missing NE gazebo porch and front bay; south stickwork porch is invented—rebuild east entry/gazebo and bay windows per Section 7.
footprintProblem: merged
Mansard main block, ells and carriage barn with ventilator give broad assemblage massing in merged footprint.
Only south/east dormer pairs modelled (two each on three sides documented), east bay windows flattened, gazebo pyramidal porch absent.
Chimneys and dentil band present, but patterned mansard shingle and stickwork identity are weak. Identity confident point-in-footprint; subdivision is merged.

## Re-judge after stage 5
Re-judge scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Ell/barn subdivision remains coarse merged massing; front windows duplicate behind the new bay and the east bay is still a solid block.
footprintProblem: merged
Gazebo porch with pyramidal roof, east stickwork link, projecting glazed front bay, and two dormers on each of three mansard sides now present; invented south porch removed.
Patterned lower mansard reads as flat brown accent and stickwork detail is schematic. Improvement from prior 2.80, no window-regularity regression beyond bay/window overlap.
