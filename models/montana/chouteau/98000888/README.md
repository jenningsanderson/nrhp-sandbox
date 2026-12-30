---
nrhp_ref: '98000888'
nrhp_refs_all:
- '98000888'
name: Square Butte Jail
state: montana
county: Chouteau
county_slug: chouteau
city: Square Butte
address: Salsbury Ave.
gers_id: 1d9b595b-14aa-4aee-9adf-07f16705437a
status: finished
publishable: true
held_reason: null
lon: -110.19939356
lat: 47.51820606
eave_height_m: 3.0
total_height_m: 3.84
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000888.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000888.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000888
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Minor: OSM footprint 5.4 x 5.26 m vs text 5.31 x 4.80 m; depth ~0.45 m over text.
    Model built at text dimensions centred in footprint.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/98000888.py
model_file: models/montana/chouteau/models-by-gers/1d9b595b-14aa-4aee-9adf-07f16705437a.gltf
index: models/montana/chouteau/index.yaml
anchor:
  lon: -110.19939356
  lat: 47.51820606
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000000e3d1867c28c5bc0b13b383355c247403d484f91c38c5bc0c97d062f55c24740b4a95f8ec38c5bc0f302eca353c24740859e2864c28c5bc0dbc01da853c247400e3d1867c28c5bc0b13b383355c24740
  bbox:
  - -110.1994365
  - 47.5181775
  - -110.1993647
  - 47.5182251
  index_anchor_offset_m: 0.75
---

# 98000888 — Square Butte Jail

Salsbury Ave., Square Butte, Chouteau County, Montana.

Status **finished**. GERS `1d9b595b-14aa-4aee-9adf-07f16705437a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000888.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- constructed of locally-quarried ashlar granite blocks (more correctly described as shonkonite) in randomly coursed rows
- The building measures 17' 5" x 15' 9" and is 10' 3" high
- The roof is also concrete with the wood grain impressions of the forms still evident
- There are windows on the east, west, and south sides. The openings measure 2' 4" x 4' 3" and are barred on the outside
- The single exterior door faces south. The opening measures 2' 10" x 6' 9"
- A brick chimney rises from a concrete pilaster between the two cell doors

## Footprint mismatch

Minor: OSM footprint 5.4 x 5.26 m vs text 5.31 x 4.80 m; depth ~0.45 m over text. Model built at text dimensions centred in footprint.

## Gaps

- Interior (entrance room, two cells, concrete partitions) not modeled - exterior only
- Randomly coursed ashlar represented by stone-course texture, individual block pattern not replicated
- Window sashes missing in nomination; openings modeled dark/barred as photographed
- Chimney brick color approximated within 4-material palette (dark brown accent)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
