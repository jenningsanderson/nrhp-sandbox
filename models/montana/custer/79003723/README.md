---
nrhp_ref: '79003723'
nrhp_refs_all:
- '79003723'
name: Miles City Waterworks Building and Pumping Plant Park
state: montana
county: Custer
county_slug: custer
city: Miles City
address: W of Miles City on Pumping Plant Rd.
gers_id: 6856713d-5838-496b-ab6d-bb81f55fbe12
status: finished
publishable: true
held_reason: null
lon: -105.8693515
lat: 46.40578486
eave_height_m: 5.0
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003723.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003723.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003723
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: Overture footprint 17.5x12.4 m vs nomination 54x35 ft (16.5x10.7 m), used
    as-is; front stair, front rock enclosure, rear lean-to/rock enclosure project outside footprint as
    photographed/described.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79003723.py
model_file: models/montana/custer/models-by-gers/6856713d-5838-496b-ab6d-bb81f55fbe12.gltf
index: models/montana/custer/index.yaml
anchor:
  lon: -105.8693515
  lat: 46.40578486
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000247b849aa1775ac0f03be180f1334740d64a32bca3775ac07da8d9a8f3334740db8b683ba6775ac032d582cdef33474029bcba19a4775ac015527e52ed334740247b849aa1775ac0f03be180f1334740
  bbox:
  - -105.869521
  - 46.40568
  - -105.8692385
  - 46.4058734
  index_anchor_offset_m: 2.09
---

# 79003723 — Miles City Waterworks Building and Pumping Plant Park

W of Miles City on Pumping Plant Rd., Miles City, Custer County, Montana.

Status **finished**. GERS `6856713d-5838-496b-ab6d-bb81f55fbe12`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79003723.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- approximately 54' X35' rectangle
- main floor, an attic level and concrete filter basins
- red brick and reinforced concrete
- hip roof also has asbestos shingles and tile hip and ridge rolls
- approached in front by 17 steps, a total rise of 10 feet
- central front door is a 4'X8' solid oak door

## Footprint mismatch

Minor: Overture footprint 17.5x12.4 m vs nomination 54x35 ft (16.5x10.7 m), used as-is; front stair, front rock enclosure, rear lean-to/rock enclosure project outside footprint as photographed/described.

## Gaps

- Heights estimated by photo proportion; Overture area-default 5.0 m rejected (raised main floor + attic hip).
- Exposed lower level modelled 2.4 m; actual grade slopes (elevated site), flat model base is a simplification.
- Rock/rubble texture is plain trim material with course lines, no stone texture; sign/lettering none in evidence.
- Water tanks/art centre and park features in nomination are separate site features, not modelled.
- Rear lean-to/rock split at one-third is per text; exact rear openings behind additions unseen.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
