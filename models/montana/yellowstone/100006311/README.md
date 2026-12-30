---
nrhp_ref: '100006311'
nrhp_refs_all:
- '100006311'
name: McKinley Elementary School
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 820 North 31st St.
gers_id: bb6b623e-c6b3-4215-8b00-d9fc43dc5ec5
status: finished
publishable: true
held_reason: null
lon: -108.51672864285713
lat: 45.78661115714286
eave_height_m: 9.81
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006311
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Major identity scope: Overture polygon is the whole present complex (74.5x63.1m
    bbox, main bar + SE wing) including the 2015 addition that nearly doubled the school; model follows
    the full polygon with original 1906 block distinguished (SW main bar, cupola) from banded-brick addition,
    rather than modeling only the 1906 building. If nomination treats addition as non-contributing, coordinator
    may w…'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100006311.py
model_file: models/montana/yellowstone/models-by-gers/bb6b623e-c6b3-4215-8b00-d9fc43dc5ec5.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.51672864285713
  lat: 45.78661115714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000015000000b82baa3418215bc089eaad81ade446400bcb44b618215bc0e968b004ade44640e268d83917215bc0d9655309aae44640663387a416215bc0d81d9c99aae44640adcbdf7316215bc0674e4d38aae446403246da7c12215bc0f4e21f11aee44640db3d2fcb0d215bc0a0d513a7a4e44640c0c3fefc08215bc0f1c1c650a9e446400639ded30b215bc0656ab702afe44640487023650b215bc0d034176eafe446406a40ce450d215bc069d3c732b3e446409b6be22e0c215bc09ecce440b4e44640cf053fbb0d215bc0c63f225cb7e44640286211c30e215bc073ff475cb6e4464016dd7a4d0f215bc0f63988e7b6e446407f9b6ad212215bc051ed1d7fb3e446407360de8813215bc062f6b2edb4e44640012c973215215bc0ec83d151b3e446402bc5e97f14215bc01637c9eab1e446408e08217b18215bc0cb63720faee44640b82baa3418215bc089eaad81ade44640
  bbox:
  - -108.5171333
  - 45.7862748
  - -108.5161736
  - 45.7868457
  index_anchor_offset_m: 16.89
---

# 100006311 — McKinley Elementary School

820 North 31st St., Billings, Yellowstone County, Montana.

Status **finished**. GERS `bb6b623e-c6b3-4215-8b00-d9fc43dc5ec5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100006311.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- J.G. Link, Billings' most celebrated architect, designed the new eight-room school on block 29 of Foster's Addition that would become McKinley Elementary School
- new McKinley School, nearly doubled in size and renovated throughout
- a new, large, high-ceilinged gym
- new addition and the renovations are fully in keeping with the classic architecture of the old building
- McKinley Elementary School was completed in 1905 and is the oldest school still in operation in Billings

## Footprint mismatch

Major identity scope: Overture polygon is the whole present complex (74.5x63.1m bbox, main bar + SE wing) including the 2015 addition that nearly doubled the school; model follows the full polygon with original 1906 block distinguished (SW main bar, cupola) from banded-brick addition, rather than modeling only the 1906 building. If nomination treats addition as non-contributing, coordinator may want original-only variant.

## Gaps

- NPS Text+Photos PDFs not digitized ('Unknown Asset' PNG both); sculpted from secondary exterior photos + summaries, labeled - no nomination Section 7 read, contributing/non-contributing status of 2015 addition unverified
- Original-vs-addition junction within main bar estimated (u=-2); cupola/balcony entrance placement from one exterior photo, principal-facade side (NW, N 31st) inferred from address + footprint
- SE wing interpreted as gym/addition from 'nearly doubled in size / new gym' summary; its exact program and roof form unseen
- Window counts on unseen elevations inferred regular; ridge 13.0/cupola 15.6 by photo proportion, eave 9.8 = Overture ML height

## Judge / review summary

_No judge/review summary recorded in index.yaml._
