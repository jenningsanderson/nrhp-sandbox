---
nrhp_ref: '98001298'
nrhp_refs_all:
- '98001298'
name: Eck, Theodore, House
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 1217 W. Fourth St.
gers_id: 5496d719-74a9-40e6-97f0-d9a209bc5174
status: finished
publishable: true
held_reason: null
lon: -112.9703679
lat: 46.1298872
eave_height_m: 4.94
total_height_m: 7.37
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001298.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001298.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001298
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
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/98001298.py
model_file: models/montana/deer_lodge/models-by-gers/5496d719-74a9-40e6-97f0-d9a209bc5174.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.9703679
  lat: 46.1298872
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000522f53ee193e5cc0c14e56b19d104740e1d5cd20193e5cc07d8f9f32a310474022776c5f1b3e5cc0f4bf01d2a310474092d0f12c1c3e5cc0387fb8509e104740522f53ee193e5cc0c14e56b19d104740
  bbox:
  - -112.9704697
  - 46.1298124
  - -112.9702837
  - 46.1299994
  index_anchor_offset_m: 2.18
---

# 98001298 — Eck, Theodore, House

1217 W. Fourth St., Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `5496d719-74a9-40e6-97f0-d9a209bc5174`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98001298.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- FOOTPRINT MISMATCH (major): Overture/OSM parallelogram 10.77x18.97m far deeper than side-gable bungalow - house sculpted in northern ~13.5m, southern ~5.5m of polygon left empty; coordinator should check join/merged rear structures.
- Eave 3.5m/ridge 6.9m/chimney 7.37m by photo ratio; ML 4.94m, generic total 9.11m rejected.
- Two historic rear garages (photo p.1 foreground) excluded - separate buildings, not in house footprint.
- Alternating clapboard reveals and brick chimney color simplified (4-material writer); east/west window exact positions partly inferred from text lists.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
