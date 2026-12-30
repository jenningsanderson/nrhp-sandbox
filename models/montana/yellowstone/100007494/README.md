---
nrhp_ref: '100007494'
nrhp_refs_all:
- '100007494'
name: Montana National Bank
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 201 North Broadway
gers_id: b2a9c7d4-6a1c-4db4-a5f7-5a668b92ca16
status: finished
publishable: true
held_reason: null
lon: -108.5064884625
lat: 45.783256625
eave_height_m: 5.0
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007494.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007494.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007494
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Good fit with note: Overture polygon 42m long x 15.1m SW facade with NW notch step
    followed as-is; polygon merges 1918 original + 1952 NE expansion into one footprint - phases distinguished
    by parapet height/cornice, junction estimated (flagged).'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100007494.py
model_file: models/montana/yellowstone/models-by-gers/b2a9c7d4-6a1c-4db4-a5f7-5a668b92ca16.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.5064884625
  lat: 45.783256625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000008000000e1fc3cfc6b205bc0f6cfd38041e44640938d075b6c205bc097adf54542e446400f92aa926d205bc0443f092241e446409ff6a5c86b205bc08d599b6b3de446408e322c906a205bc04b08b18e3ee4464061c66f6564205bc09c64f55844e4464055713ed065205bc01dad6a4947e44640e1fc3cfc6b205bc0f6cfd38041e44640
  bbox:
  - -108.5066878
  - 45.7831244
  - -108.5061277
  - 45.7834255
  index_anchor_offset_m: 13.08
---

# 100007494 — Montana National Bank

201 North Broadway, Billings, Yellowstone County, Montana.

Status **finished**. GERS `b2a9c7d4-6a1c-4db4-a5f7-5a668b92ca16`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100007494.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The three-story Neoclassical Revival style building features Ionic columns, a stepped and dentilled (tooth-like) cornice, and a balustraded parapet
- commissioned Omaha architect George Prinz to design a building that conveyed the institution's reliability and permanence
- post-war economic boom prompted a 1952 remodel and expansion designed by Orr Pickering and Associates
- northeast corner of the intersection of Broadway and 2nd Avenue North
- Montana National Bank building, as listed on the National Register of Historic Places, has been a staple to the City of Billings since 1918

## Footprint mismatch

Good fit with note: Overture polygon 42m long x 15.1m SW facade with NW notch step followed as-is; polygon merges 1918 original + 1952 NE expansion into one footprint - phases distinguished by parapet height/cornice, junction estimated (flagged).

## Gaps

- NPS Text+Photos PDFs not digitized ('Unknown Asset' PNG both); sculpted from Historic Montana 3430 images/text, labeled - no nomination Section 7 read
- Frieze lettering 'THE MONTANA NATIONAL BANK' omitted (blank panel); lattice grilles approximated with mullion/bar grid, not diagonal lattice
- Original/1952-expansion junction along 2nd Ave estimated at u=+1 from parapet step in 2026 photo; expansion window rhythm approximate
- Heights cornice 11.4/parapet 12.8/expansion 10.6 by photo proportion vs 15.1m facade; manifest area-default 5.0m rejected

## Judge / review summary

_No judge/review summary recorded in index.yaml._
