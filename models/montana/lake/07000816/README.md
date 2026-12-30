---
nrhp_ref: 07000816
nrhp_refs_all:
- 07000816
name: Big Arm School
state: montana
county: Lake
county_slug: lake
city: Big Arm
address: 7th and D Sts.
gers_id: 40419e2e-1048-44d5-a399-656e099e8b48
status: finished
publishable: true
held_reason: null
lon: -114.29584581428571
lat: 47.796688114285715
eave_height_m: 5.0
total_height_m: 7.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000816.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000816.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000816
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: ML footprint 22.85x14.48m is merged/oversized vs documented 36x24ft (10.97x7.32m)
    school. Model anchored on footprint east lobe (school+porch); western merged lobe left empty.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/07000816.py
model_file: models/montana/lake/models-by-gers/40419e2e-1048-44d5-a399-656e099e8b48.gltf
index: models/montana/lake/index.yaml
anchor:
  lon: -114.29584581428571
  lat: 47.796688114285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000700000086d6790aef925cc03fa65ab0f9e54740a53d14bbec925cc045ab49a6f9e54740930035b5ec925cc02672c119fce547402b2680acf1925cc0af27ba2efce54740252191b6f1925cc09f86b9eef7e547406e94ab0eef925cc010ccd1e3f7e5474086d6790aef925cc03fa65ab0f9e54740
  bbox:
  - -114.296003
  - 47.7966275
  - -114.2956975
  - 47.7967585
  index_anchor_offset_m: 3.45
---

# 07000816 — Big Arm School

7th and D Sts., Big Arm, Lake County, Montana.

Status **finished**. GERS `40419e2e-1048-44d5-a399-656e099e8b48`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000816.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, wood-frame, 36' x 24' school faces east
- front gable roof covered with metal sheeting
- Gable returns accentuate the wood-shingle gable ends
- original narrow clapboard siding is intact
- modern (1975) enclosed front gabled porch
- centered entry with one single, two-over-two double-hung window on either side

## Footprint mismatch

MAJOR: ML footprint 22.85x14.48m is merged/oversized vs documented 36x24ft (10.97x7.32m) school. Model anchored on footprint east lobe (school+porch); western merged lobe left empty.

## Gaps

- Photos PDF is NPS not-digitized placeholder; photos viewed embedded in Text PDF pp.20-23.
- North windows shown unboarded per S7; 2007 photo p.21 shows them covered/boarded.
- Brick chimney from materials list only, not visible in photos; position near west ridge inferred.
- Two contributing outhouses north of school not modeled (separate resources).
- Eave 3.5m/peak 6.6m from photo proportion; manifest area-default 5.0/7.91m rejected.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
