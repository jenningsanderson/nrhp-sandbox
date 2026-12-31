---
nrhp_ref: 84000522
name: St. Mark's Episcopal Church
state: new-hampshire
county: grafton
city: Ashland
address: 6--8 Highland St.
gers_id: 8f2c548a-a55d-416a-8279-b1bca4bef74f
overture_version: 2
status: finished
held_reason: null
lon: -71.6317666
lat: 43.69645023333334
eave_height_m: 5.2
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000522.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000522.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000522
sculpt: sculpt.py
anchor:
  lon: -71.6317666
  lat: 43.69645023333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000eac3c43071e851c07653ca6b25d9454085741d4f70e851c0c410efef22d94540b6018ef36de851c03bb1e2af24d945406e6935246ee851c0ffac9e3825d94540c28135736de851c0462b52bc25d945406e6935246ee851c0337271af27d94540eac3c43071e851c07653ca6b25d94540
  bbox:
  - -71.6319086
  - 43.6963787
  - -71.6316803
  - 43.6965236
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 495f6d67-e817-46f5-a782-c7e4816f3e9f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000522 — St. Mark's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, text+photos)

1859 Gothic Revival half-timber brick-infill church, granite foundation, nave west gable to street, narrower lower chancel east with semicircular apse half-conical roof, south entry porch and tall SE tower/belfry spire, north vestry/organ shed additions, cinquefoil stained windows, flaring eaves brackets, crosses. Parish house downhill south not in chosen footprint. Photo 1 viewed.

## Match decision

REJECTED top 96803702 unnamed 218m2 at duplicated Town Hall point and 419972c3 Town Hall. Reassigned 8f2c548a v2 score23.1 dist49.6m area150.8 name Saint Marks Episcopal Church - name/identity convergence, point error explained.
Identity: confident by name: Saint Marks Episcopal Church; NRHP point duplicates Town Hall point.
Anchor = footprint ring vertex-mean (-71.6317666, 43.69645023333334), never the NRHP point [-71.63214811699999, 43.69686908500006].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 25.0°).
2. Openings/features: bay rhythm, doors, windows, dormers per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/veranda/steps, crosses/clocks as documented; lettering not modelled.

Heights eave 5.2 m / total 15.2 m from nomination form and photo proportion.
Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 84000522 St. Mark's Episcopal Church
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 4/4/4/3/3 = 3.6
Verdict: PASS
Largest discrepancy: Half-timbering is only thin strips and parish house is excluded; strengthen timber pattern.
footprintProblem: complex
Nave, narrower chancel, semicircular apse, south porch and SE tower/spire match photo.
Cinquefoil/gothic windows and crosses are present; west gable disc is plausible.
Brick-infill palette is brownish and half-timber strips are too sparse to read.
Named church footprint is confident but small; downhill parish house is a missing complex member.
