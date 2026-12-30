---
nrhp_ref: '97000581'
nrhp_refs_all:
- '97000581'
name: Minthorn Hall
state: oregon
county: Yamhill
county_slug: yamhill
city: Newberg
address: North St. on the George Fox University Campus
gers_id: c56fc462-82dd-43bc-a692-aea32f052e51
status: finished
publishable: true
held_reason: null
lon: -122.96794605000001
lat: 45.303997933333335
eave_height_m: 7.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000581.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000581.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000581
  review: pipeline/manual-review/97000581-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/97000581.py
model_file: models/oregon/yamhill/models-by-gers/c56fc462-82dd-43bc-a692-aea32f052e51.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -122.96794605000001
  lat: 45.303997933333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000600000097ae601bf1bd5ec0c9022670eba64640b85e2e3df5bd5ec034434f6feba64640eefec23cf5bd5ec0484a1f5fe7a64640dd26dc2bf3bd5ec0484a1f5fe7a6464097ae601bf1bd5ec0484a1f5fe7a6464097ae601bf1bd5ec0c9022670eba64640
  bbox:
  - -122.9680932
  - 45.3039359
  - -122.967841
  - 45.30406
  index_anchor_offset_m: 1.65
---

# 97000581 — Minthorn Hall

North St. on the George Fox University Campus, Newberg, Yamhill County, Oregon.

Status **finished**. GERS `c56fc462-82dd-43bc-a692-aea32f052e51`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000581.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
