---
nrhp_ref: 08001228
nrhp_refs_all:
- 08001228
name: Oliver Building
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 2702 Montana Ave.
gers_id: 12e8e46d-3d80-471b-8925-932de5eb6e28
status: finished
publishable: true
held_reason: null
lon: -108.50405341999999
lat: 45.78143758
eave_height_m: 10.22
total_height_m: 16.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001228.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001228.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001228
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: Overture footprint is a 91x23.5m rotated rectangle (~2140 m2), far larger
    than 37500 sq ft / 4 floors (~871 m2). Modeled evidence form 37x23.5m anchored at east/N 27th corner
    along north/Montana Ave edge; western portion of polygon left empty (likely merged neighbouring warehouse/parking).'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/08001228.py
model_file: models/montana/yellowstone/models-by-gers/12e8e46d-3d80-471b-8925-932de5eb6e28.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.50405341999999
  lat: 45.78143758
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000e717ca2e3d205bc0873c388e0ee4464038691a144d205bc089a18b3cffe34640105201414a205bc057ba1688f9e34640be00b15b3a205bc0ea149ada08e44640e717ca2e3d205bc0873c388e0ee44640
  bbox:
  - -108.5047045
  - 45.7810526
  - -108.5035619
  - 45.7816942
  index_anchor_offset_m: 9.41
---

# 08001228 — Oliver Building

2702 Montana Ave., Billings, Yellowstone County, Montana.

Status **finished**. GERS `12e8e46d-3d80-471b-8925-932de5eb6e28`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08001228.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- four-story, 37,500 square-foot brick commercial building with a concrete foundation
- flat roof that is constructed of a wood structure and a thermoplastic polyolefin (TPO) membrane
- two primary facades face east onto North 27th Street and north onto Montana Avenue
- majority are large plate glass with transoms
- second, third, and fourth floors have an established rhythm of punched opening pairs
- light brown brick accented with dark brown brick headers and sills at all of the windows

## Footprint mismatch

MAJOR: Overture footprint is a 91x23.5m rotated rectangle (~2140 m2), far larger than 37500 sq ft / 4 floors (~871 m2). Modeled evidence form 37x23.5m anchored at east/N 27th corner along north/Montana Ave edge; western portion of polygon left empty (likely merged neighbouring warehouse/parking).

## Gaps

- TEXT-ONLY: Photos PDF is NPS not-yet-digitized placeholder (p.1 viewed); fenestration counts from Section 7 rhythm + Historic Montana corner photo, not nomination photos.
- FOOTPRINT MAJOR mismatch (see footprintMismatch); west party wall placement inferred from floor area.
- Height inferred 14.6m parapet; Overture ML 10.22m rejected as too low for 4 tall stories + basement.
- Rear window/fire-escape layout simplified; penthouse sizes inferred.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
