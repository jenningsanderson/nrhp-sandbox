---
nrhp_ref: '100002297'
nrhp_refs_all:
- '100002297'
name: Gird Point Lookout
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: Gird Pt., Sapphire Mts., Bitterroot NF
gers_id: 25256328-6c01-41cd-a32b-60923447afc4
status: finished
publishable: true
held_reason: null
lon: -113.9114636
lat: 46.20746924
eave_height_m: 3.0
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002297.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002297.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002297
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'OSM footprint diamond 4.9x4.5m vs cab 14x14ft (4.27m): read as catwalk extent;
    cab modelled 4.27m square, catwalk 5.1m, 45deg cardinal alignment matches footprint edges. Stair/catwalk
    overhang footprint on SE side.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100002297.py
model_file: models/montana/ravalli/models-by-gers/25256328-6c01-41cd-a32b-60923447afc4.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -113.9114636
  lat: 46.20746924
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000db47b8da547a5cc03afeb04a8e1a4740f88bd992557a5cc06ff7cd588f1a47406fd34444567a5cc0f96a47718e1a47401cef8e8c557a5cc0c4712a638d1a4740db47b8da547a5cc03afeb04a8e1a4740
  bbox:
  - -113.9115153
  - 46.2074398
  - -113.9114291
  - 46.2074996
  index_anchor_offset_m: 0.66
---

# 100002297 — Gird Point Lookout

Gird Pt., Sapphire Mts., Bitterroot NF, Hamilton, Ravalli County, Montana.

Status **finished**. GERS `25256328-6c01-41cd-a32b-60923447afc4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100002297.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 14-foot by 14foot wood frame lookout cab with a pyramidal roof built atop a 10-foot high, log tower
- tower and cab are aligned so that they sit at a 45 degree angle to the cardinal directions
- entry into the lookout house is located at the east end of the southwest-facing wall
- Four nine-light windows are located in the wall west of the entry
- remaining three walls each contain five, nine-light, wood windows
- Each of the lookout cab’s four walls has two top-hinged shutters

## Footprint mismatch

OSM footprint diamond 4.9x4.5m vs cab 14x14ft (4.27m): read as catwalk extent; cab modelled 4.27m square, catwalk 5.1m, 45deg cardinal alignment matches footprint edges. Stair/catwalk overhang footprint on SE side.

## Gaps

- TEXT-ONLY: Photos PDF placeholder; no photos viewed (photo-log captions used for viewpoints)
- Cab wall/roof heights not in text; eave 5.55m/apex 6.85m estimated, tower 3.05m is text 10ft; total 7.4m is lightning rod, stove pipe 7.3m
- Shutters modelled open (text describes open position/struts, does not state survey position)
- Contributing outhouse ~120ft NE not modelled (only matched building); helipad/comms pole noncontributing, not modelled
- Siding/roof colors not stated; weathered wood/cedar tones chosen. Hog-wire rendered as mid line only

## Judge / review summary

_No judge/review summary recorded in index.yaml._
