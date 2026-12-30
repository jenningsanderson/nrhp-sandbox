---
nrhp_ref: '86002066'
nrhp_refs_all:
- '86002066'
name: Recreation Hall
state: montana
county: Valley
county_slug: valley
city: Fort Peck
address: Missouri Ave.
gers_id: 7a1f27eb-fa42-4bd4-89e4-167d197076c7
status: finished
publishable: true
held_reason: null
lon: -106.45094950769231
lat: 48.00560355384615
eave_height_m: 6.4
total_height_m: 9.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002066.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002066.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002066
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Major (ML only): footprint main rectangle 39.5x21.5m (uv u-14.8..24.7, v-10.9..10.6)
    fits rectangular gym hall/lot, but NW lobe extends ~9m beyond front gable and wider than building
    (u-23.7..-13.6) — ML merge, excluded; model is main rectangle with 3.4m front porch at WNW gable.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86002066.py
model_file: models/montana/valley/models-by-gers/7a1f27eb-fa42-4bd4-89e4-167d197076c7.gltf
index: models/montana/valley/index.yaml
anchor:
  lon: -106.45094950769231
  lat: 48.00560355384615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000d000000be9c7ef5dd9c5ac0c1882249b5004840c8a87c19d69c5ac00b05114eb00048402e49af17d49c5ac044f174f8b5004840f55cf0b3db9c5ac0128942cbba0048407e88b25cdb9c5ac06ace0bc1bb004840bffedab0dc9c5ac0d522a298bc0048406b73ad07dd9c5ac07cddd8a2bb004840591c29b6dd9c5ac03ba69311bc004840ed48f59ddf9c5ac097d52ab0b6004840ffb68201df9c5ac0fc862e4db600484040d42247df9c5ac0f168e388b5004840fa861d21de9c5ac04a86d2cdb4004840be9c7ef5dd9c5ac0c1882249b5004840
  bbox:
  - -106.4511485
  - 48.0053804
  - -106.4504451
  - 48.0057555
  index_anchor_offset_m: 10.87
---

# 86002066 — Recreation Hall

Missouri Ave., Fort Peck, Valley County, Montana.

Status **finished**. GERS `7a1f27eb-fa42-4bd4-89e4-167d197076c7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002066.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- built in the Swiss Chalet style during the construction camp era
- It is a one-story building, constructed in a rectangular plan
- houses a gymnasium and stage and has a gabled roof
- wood frame, wood horizontal siding, and composition roofing
- Swiss Chalet buildings at Fort Peck were stained either brown or gray. The trim, in each case, was slightly darker
- large signs which say "Recreation Hall"

## Footprint mismatch

Major (ML only): footprint main rectangle 39.5x21.5m (uv u-14.8..24.7, v-10.9..10.6) fits rectangular gym hall/lot, but NW lobe extends ~9m beyond front gable and wider than building (u-23.7..-13.6) — ML merge, excluded; model is main rectangle with 3.4m front porch at WNW gable.

## Gaps

- ML footprint NW lobe excluded as merge (see footprintMismatch); porch depth from photos
- Ridge monitor from photo p.1 second peak only; text silent, size/position approximate
- Side/rear fenestration sparse in photos (trees/boarded); regularised small boarded windows inferred
- Stain colour dark brown-gray chosen within text's brown-or-gray range; B/W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml._
