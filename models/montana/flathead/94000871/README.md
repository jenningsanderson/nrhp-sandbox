---
nrhp_ref: '94000871'
nrhp_refs_all:
- '94000871'
name: Bader--Jaquette and Westwang Houses and Rental Property
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 46 and 36 5th Ave. W.
gers_id: 5f41470a-4cdd-4302-aebb-f88cb859294e
status: finished
publishable: true
held_reason: null
lon: -114.32117573999999
lat: 48.196672639999996
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000871.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000871.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000871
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
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000871.py
model_file: models/montana/flathead/models-by-gers/5f41470a-4cdd-4302-aebb-f88cb859294e.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.32117573999999
  lat: 48.196672639999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000001d0247028d945cc0f4273b472e194840daa7887890945cc0b9cd0afb2c194840ceb74fd88f945cc0d3495b012a19484011120e628c945cc00ea48b4d2b1948401d0247028d945cc0f4273b472e194840
  bbox:
  - -114.3213178
  - 48.1965944
  - -114.3210683
  - 48.1967248
  index_anchor_offset_m: 1.93
---

# 94000871 — Bader--Jaquette and Westwang Houses and Rental Property

46 and 36 5th Ave. W., Kalispell, Flathead County, Montana.

Status **finished**. GERS `5f41470a-4cdd-4302-aebb-f88cb859294e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000871.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- SCOPE: listing 3 contributing houses (46+36 5th Ave W, 521 1st St W); GERS polygon only 46 5th main house, only it modeled. Others need separate footprints.
- Eave 6.2m ML height; ridge 8.7/gable 9.0m photo proportion.
- Shingle/clapboard only floor band (single wall texture); north/west rhythm partly inferred.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
