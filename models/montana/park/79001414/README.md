---
nrhp_ref: '79001414'
nrhp_refs_all:
- '79001414'
name: KPRK Radio
state: montana
county: Park
county_slug: park
city: Livingston
address: E of Livingston off U.S. 89
gers_id: b6f5a64a-d0a2-474a-8dd6-8f5fb0876c2c
status: finished
publishable: true
held_reason: null
lon: -110.54067300000001
lat: 45.672729880000006
eave_height_m: 4.41
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001414.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001414.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001414
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: Footprint parallelogram 16.5x7.7m vs text 50x20ft (15.2x6.1m) plus vestibule projection;
    depth fits with vestibule, length ~1.3m oversized. Sculpted text dimensions on footprint 27.7deg axis,
    front NW per photo caption (looking southeast).
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79001414.py
model_file: models/montana/park/models-by-gers/b6f5a64a-d0a2-474a-8dd6-8f5fb0876c2c.gltf
index: models/montana/park/index.yaml
anchor:
  lon: -110.54067300000001
  lat: 45.672729880000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000004199ebd998a25bc051f86c1d1cd64640ed97f49c99a25bc0df3653211ed64640da4ea5b09ca25bc0f898fedb1bd6464063f030ed9ba25bc06a5a18d819d646404199ebd998a25bc051f86c1d1cd64640
  bbox:
  - -110.5408136
  - 45.6726637
  - -110.5405793
  - 45.6727945
  index_anchor_offset_m: 1.82
---

# 79001414 — KPRK Radio

E of Livingston off U.S. 89, Livingston, Park County, Montana.

Status **finished**. GERS `b6f5a64a-d0a2-474a-8dd6-8f5fb0876c2c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001414.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1-story, detached wood-frame white stuccoed structure of rectangular plan, approximately 50' x 20'
- asymmetrically placed semi-circular vestibule, crowned with a four-tiered, round roof structure
- miniature simulated radio tower, a tripod circled by bands of black metal
- Glass block fills vestibule windows and the narrow vertical openings at the corners
- larger letters appear in black sheet metal along the top of the front facade over large plate-glass windows
- Above and below these windows are smooth bands, once bright red, as was the front door

## Footprint mismatch

Footprint parallelogram 16.5x7.7m vs text 50x20ft (15.2x6.1m) plus vestibule projection; depth fits with vestibule, length ~1.3m oversized. Sculpted text dimensions on footprint 27.7deg axis, front NW per photo caption (looking southeast).

## Gaps

- Neon roof letters (original, removed) not modeled; facade letters are simplified stroke geometry
- Rear/side fenestration inferred (only front photo)
- Red bands/door rendered dark-red accent (4-material limit); letters/glass share accent

## Judge / review summary

_No judge/review summary recorded in index.yaml._
