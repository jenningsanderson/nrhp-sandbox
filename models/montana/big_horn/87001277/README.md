---
nrhp_ref: '87001277'
nrhp_refs_all:
- '87001277'
name: Ryan's, John, House
state: montana
county: Big Horn
county_slug: big_horn
city: Lodge Grass
address: 15 N. Helen St.
gers_id: eb8d5b95-2e1c-4b56-8bfd-c676777061d0
status: finished
publishable: true
held_reason: null
lon: -107.36451134285714
lat: 45.31439267142857
eave_height_m: 5.0
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001277.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001277.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001277
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR: Microsoft ML footprint is a 6.3x17.4 m hexagon long N-S (73 m2, low confidence/provisional,
    NRHP point 15.1 m away) whereas text+photo give a house long E-W with west gable front facing Helen
    Street. Evidence form sculpted E-W centred on footprint centroid; polygon orientation not followed.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001277.py
model_file: models/montana/big_horn/models-by-gers/eb8d5b95-2e1c-4b56-8bfd-c676777061d0.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.36451134285714
  lat: 45.31439267142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000645f0dab53d75ac0f338b12c3da846409989d81654d75ac076bba8273da84640161eea2d54d75ac0b5b2333b41a84640347914f854d75ac0e536d03241a846406f078fdb54d75ac09ac5d5123ca8464052222ea553d75ac0e7be41203ca84640645f0dab53d75ac0f338b12c3da84640
  bbox:
  - -107.3645611
  - 45.3143333
  - -107.3644803
  - 45.3144907
  index_anchor_offset_m: 4.33
---

# 87001277 — Ryan's, John, House

15 N. Helen St., Lodge Grass, Big Horn County, Montana.

Status **finished**. GERS `eb8d5b95-2e1c-4b56-8bfd-c676777061d0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001277.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular one story wood frame dwelling
- modified gable roof, and brackets under the eaves
- covered porch, with a shed roof and brick pillar support on the northwestern corner
- west elevation is a brick chimney in the center, with two sets of multi-paned windows, one on either side, with bracked window boxes under them
- front (west) facade, facing Helen Street

## Footprint mismatch

MAJOR: Microsoft ML footprint is a 6.3x17.4 m hexagon long N-S (73 m2, low confidence/provisional, NRHP point 15.1 m away) whereas text+photo give a house long E-W with west gable front facing Helen Street. Evidence form sculpted E-W centred on footprint centroid; polygon orientation not followed.

## Gaps

- Siding colour not stated; pale colour from B/W photos
- North/east fenestration inferred; snow/evergreens obscure p.1, p.3 is key view
- East wing dimensions inferred from photo; text does not describe wing explicitly
- Heights by photo proportion; manifest area-default 5.0/8.13 m rejected

## Judge / review summary

_No judge/review summary recorded in index.yaml._
