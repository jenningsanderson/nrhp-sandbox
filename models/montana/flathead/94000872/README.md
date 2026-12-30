---
nrhp_ref: '94000872'
nrhp_refs_all:
- '94000872'
name: Beaman House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 230 Fourth Ave. W.
gers_id: 4474906c-3f52-4353-a2f4-cd2426ae8290
status: finished
publishable: true
held_reason: null
lon: -114.31914300000001
lat: 48.195092
eave_height_m: 5.22
total_height_m: 9.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000872.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000872.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000872
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: 'Minor: OSM quad (11.4m east facade x 13.9m deep) includes the rear one-story addition;
    main/addition split inferred, entry porch and north exterior stair project beyond the polygon. Garage
    not in footprint and not modeled.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000872.py
model_file: models/montana/flathead/models-by-gers/4474906c-3f52-4353-a2f4-cd2426ae8290.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31914300000001
  lat: 48.195092
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000034015376e945cc0e5d022dbf918484057b439ce6d945cc011001c7bf61848408e7747c66a945cc02828452bf71848403a03232f6b945cc02c7de882fa184840034015376e945cc0e5d022dbf9184840
  bbox:
  - -114.319227
  - 48.195022
  - -114.319017
  - 48.195145
  index_anchor_offset_m: 1.79
---

# 94000872 — Beaman House

230 Fourth Ave. W., Kalispell, Flathead County, Montana.

Status **finished**. GERS `4474906c-3f52-4353-a2f4-cd2426ae8290`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000872.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story building with a hipped roof and four intersecting gabled wings
- wood frame with brick veneer on the first floor and wood shingles above
- The brick chimney is central
- leaded glass in the first floor window transoms on the east elevation
- The entry on the southeast has a hipped roof
- The north end of the building has an exterior stairway to the third floor

## Footprint mismatch

Minor: OSM quad (11.4m east facade x 13.9m deep) includes the rear one-story addition; main/addition split inferred, entry porch and north exterior stair project beyond the polygon. Garage not in footprint and not modeled.

## Gaps

- Main-block/rear-addition split of the 13.9m-deep footprint is inferred; porch and north stair projections are not in the footprint.
- Eave 6.6m / peak 9.85m from photo proportion; Overture ML height 5.22m is below a two-story eave and was rejected.
- North stair/balcony exact run inferred from photo p.3; south/west fenestration inferred.
- Shingled upper uses flat trim material (4-material limit); brick texture only on first floor.
- Noncontributing rear garage (photo p.11) not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
