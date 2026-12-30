---
nrhp_ref: '06000041'
nrhp_refs_all:
- '06000041'
name: Boles, Charles, House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 40 Appleway Dr.
gers_id: 2a1e6b68-9d92-4cdc-8854-bbeb5371dac6
status: finished
publishable: true
held_reason: null
lon: -114.33550171111112
lat: 48.197358433333335
eave_height_m: 5.62
total_height_m: 8.38
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000041.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000041.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000041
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
source_script: pipeline/manual/06000041.py
model_file: models/montana/flathead/models-by-gers/2a1e6b68-9d92-4cdc-8854-bbeb5371dac6.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.33550171111112
  lat: 48.197358433333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000447a9b487a955cc00c6256de44194840bbdbab457a955cc07ac8940f4119484051e9712978955cc0cdc6ef1241194840e6a8482a78955cc0556243dc4119484063f83e0b78955cc0556243dc41194840c317810c78955cc04f571c73431948407b7f283d78955cc04f571c7343194840103fff3d78955cc0cba0dae044194840447a9b487a955cc00c6256de44194840
  bbox:
  - -114.3355886
  - 48.197298
  - -114.3354519
  - 48.1974145
  index_anchor_offset_m: 1.88
---

# 06000041 — Boles, Charles, House

40 Appleway Dr., Kalispell, Flathead County, Montana.

Status **finished**. GERS `2a1e6b68-9d92-4cdc-8854-bbeb5371dac6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06000041.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one and one-half story blond brick building with an intersecting gable roofline
- taller south gable runs east-west, while the north gable runs north-south
- steep 12x12 pitch of the roof
- False half-timbering in the gable ends
- wide, one-story gabled entry protrudes from the front elevation, just off-center to the south
- ribbon of three nine-over-one double hung windows is set to the south of the door

## Gaps

- Cold-storage shed (contributing) and garage (non-contributing) are separate buildings not in this footprint, omitted.
- Modern wheelchair ramp omitted; entry sculpted deeper than footprint east bump per photo.
- Breakfast-nook shed extension and balcony rail simplified; heights from 12/12 pitch + photo proportion.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
