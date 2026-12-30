---
nrhp_ref: '92000782'
nrhp_refs_all:
- '92000782'
name: Florence Hotel
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 111 N. Higgins Ave.
gers_id: 110c5bf5-4c46-43e7-907d-96ccdd130393
status: finished
publishable: true
held_reason: null
lon: -113.99571607777777
lat: 46.87060358888888
eave_height_m: 26.5
total_height_m: 28.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000782.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000782.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000782
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Overture polygon ~75x63m covers main block + garage + 1-story wing with ML-smoothed
    corners/neighbours. East edge (50.7m) and south edge (40m) used as street-facade datum; main block
    44x30m, garage/wing west along south, NW polygon area left empty rather than fabricated.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92000782.py
model_file: models/montana/missoula/models-by-gers/110c5bf5-4c46-43e7-907d-96ccdd130393.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99571607777777
  lat: 46.87060358888888
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000900000046239f57bc7f5cc01747e5266a6f47404481e3d7b47f5cc0c7bc8e38646f47403bb7bf69b07f5cc0de9f41f9716f4740f5d72b2cb87f5cc0edb60bcd756f47402a4712ceb87f5cc030dae385746f474017b9a7abbb7f5cc0ed82c135776f4740d5c3e116bd7f5cc0a17b20c3746f474050bfb0a1c07f5cc056c8a6a66e6f474046239f57bc7f5cc01747e5266a6f4740
  bbox:
  - -113.9961323
  - 46.870246
  - -113.9951424
  - 46.8708255
  index_anchor_offset_m: 13.74
---

# 92000782 — Florence Hotel

111 N. Higgins Ave., Missoula, Missoula County, Montana.

Status **finished**. GERS `110c5bf5-4c46-43e7-907d-96ccdd130393`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000782.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Art Moderne style hotel building constructed of reinforced concrete
- main component extends seven stories above street level, with a one story wing which extends westward along Front Street
- smooth-faced concrete piers dominate the facade
- continuous horizontal banding of terra cotta tile wraps the south and east facades
- Prominent square window bays form vertical tiers up the east, west and south elevations
- projecting glass block balconies, and by a decorative cap that rises above the parapet

## Footprint mismatch

Overture polygon ~75x63m covers main block + garage + 1-story wing with ML-smoothed corners/neighbours. East edge (50.7m) and south edge (40m) used as street-facade datum; main block 44x30m, garage/wing west along south, NW polygon area left empty rather than fabricated.

## Gaps

- Blade-sign and marquee lettering omitted (blank)
- Terra-cotta spandrels represented by trim bands, not individual tile
- Garage interior levels (3 below/above not in use) not modelled; 2 above-ground levels shown
- Penthouse form inferred (flat roof not visible in photos)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
