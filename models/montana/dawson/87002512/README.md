---
nrhp_ref: '87002512'
nrhp_refs_all:
- '87002512'
name: Glendive City Water Filtration Plant
state: montana
county: Dawson
county_slug: dawson
city: Glendive
address: 420 W. Bell St.
gers_id: 2891934c-c448-4a93-8f26-a19d36e521b1
status: finished
publishable: true
held_reason: null
lon: -104.7178453
lat: 47.10594014444444
eave_height_m: 5.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002512.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002512.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002512
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: OSM polygon (25.4x13.5m) merges historic west block with eastern flat additions/deck;
    eastern diagonal edge only approximates the curved 1960 east wall, and the south concrete porch/steps
    project beyond the polygon's south wall line. Historic/flat-wing split inside polygon is interpretation
    of text+photos.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87002512.py
model_file: models/montana/dawson/models-by-gers/2891934c-c448-4a93-8f26-a19d36e521b1.gltf
index: models/montana/dawson/index.yaml
anchor:
  lon: -104.7178453
  lat: 47.10594014444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000090000007a9e89faee2d5ac068d201a4918d4740b933b852f42d5ac06876dd5b918d47405f196547f42d5ac0bdc85fb58d8d474019a1e936f22d5ac0465046a68d8d4740c01369d1f12d5ac02893bf208e8d4740f0106b96f02d5ac01684f23e8e8d4740f0106b96f02d5ac06391cb248f8d474086915ed4ee2d5ac057e311818f8d47407a9e89faee2d5ac068d201a4918d4740
  bbox:
  - -104.7180373
  - 47.1058853
  - -104.717702
  - 47.1060071
  index_anchor_offset_m: 3.86
---

# 87002512 — Glendive City Water Filtration Plant

420 W. Bell St., Glendive, Dawson County, Montana.

Status **finished**. GERS `2891934c-c448-4a93-8f26-a19d36e521b1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002512.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- front portion of the building, which is oriented toward Bell St., was built in 1917, and is a one-story, rectangular, brick structure divided into three front and three side bays
- The gable roof is covered with cedar shingles and features overhanging eaves with exposed rafter tails, wide gable end fascia with exposed purlins and diagonal support braces (king post, collar beams, and tie beam)
- pilasters flank each window opening along the side elevations
- An elevated, concrete porch with thick concrete railings is centered on the south (primary) facade
- A two-story, brick addition was built onto the rear of the building in 1923
- This part of the building has a hip roof covered with cedar shingles

## Footprint mismatch

OSM polygon (25.4x13.5m) merges historic west block with eastern flat additions/deck; eastern diagonal edge only approximates the curved 1960 east wall, and the south concrete porch/steps project beyond the polygon's south wall line. Historic/flat-wing split inside polygon is interpretation of text+photos.

## Gaps

- No Overture height (manifest area-default 5m rejected); heights from stories/photo proportion, silo height estimated
- Brick colour unstated in text; pale painted brick from B/W photos
- East wing internal flocculator/1960 division and silo exact position not documented in photos (silo not visible in pp.1,3,5)
- Settling basins/replacement plant excluded per nomination boundary

## Judge / review summary

_No judge/review summary recorded in index.yaml._
