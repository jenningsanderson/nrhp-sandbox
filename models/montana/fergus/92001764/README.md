---
nrhp_ref: '92001764'
nrhp_refs_all:
- '92001764'
name: Mill House
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: MT 466 4.5 mi. SE of Lewistown, along Spring Cr.
gers_id: 3161c23c-15a5-45af-92e4-ab6ab89d94ff
status: finished
publishable: true
held_reason: null
lon: -109.35821274545455
lat: 47.019373990909095
eave_height_m: 3.77
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001764.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001764.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001764
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: ML footprint merges main/wing/deck canopy/flat additions into one stepped polygon;
    masses placed inside it, approximate where ML edges merge roofs. Garages separate, not modeled.
  gaps_count: null
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92001764.py
model_file: models/montana/fergus/models-by-gers/3161c23c-15a5-45af-92e4-ab6ab89d94ff.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.35821274545455
  lat: 47.019373990909095
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b000000c23c1a3ded565bc0e6351bd0778247409303d1eeeb565bc00a96349078824740755d537bec565bc0bbf2b4577a824740d0697121ea565bc0444651b17b824740cf38c3c3ea565bc0cc7f48bf7d82474016270868ec565bc0f0b787ce7c8247407b0382efec565bc06c5d6a847e8247401a1deb3df0565bc0cc0fb79e7c824740df1edf39ef565bc015b47f547982474098a3c7efed565bc07ad514127a824740c23c1a3ded565bc0e6351bd077824740
  bbox:
  - -109.3584132
  - 47.0192814
  - -109.3580402
  - 47.019486
  index_anchor_offset_m: 2.7
---

# 92001764 — Mill House

MT 466 4.5 mi. SE of Lewistown, along Spring Cr., Lewistown, Fergus County, Montana.

Status **finished**. GERS `3161c23c-15a5-45af-92e4-ab6ab89d94ff`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001764.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- coursed ashlar building ... partially bridges upper Spring Creek
- dominant original mass is a stone, two-story, steeply gabled-roofed, rectangular volume
- one-story medium slope gable-roofed stone wing ... approximately half the width of the larger wing
- central stair at the intersection of the two wings ... exterior walls around the stair ... vertical cedar siding
- One-story flat roof elements ... across the front (streamside) ... turn the corner of the downstream elevation
- full-width one-story shed roof addition extends across the upstream end

## Footprint mismatch

ML footprint merges main/wing/deck canopy/flat additions into one stepped polygon; masses placed inside it, approximate where ML edges merge roofs. Garages separate, not modeled.

## Gaps

- S
- e
- e
-  
- R
- E
- V
- I
- E
- W
- .
- m
- d
-  
- g
- a
- p
- s
-  
- s
- e
- c
- t
- i
- o
- n

## Judge / review summary

_No judge/review summary recorded in index.yaml._
