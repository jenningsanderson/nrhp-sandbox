---
nrhp_ref: '100004710'
nrhp_refs_all:
- '100004710'
name: McCrossin, James, Cabin
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: 1237 MT 93 S.
gers_id: 7f690847-f64a-45f7-9fff-1b405a994ef1
status: finished
publishable: true
held_reason: null
lon: -114.181509
lat: 46.1714546
eave_height_m: 3.12
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004710.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004710.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004710
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'Oversized: Overture polygon 12.0x8.0m vs text walls 26x20ft (7.92x6.10m); evidently
    traces roof extensions/deck. Evidence form sculpted: walls 7.92x6.10, roof 12.8m total with 2.44m
    extensions both ends slightly exceeding footprint ends, roof width 6.9m inside footprint width.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100004710.py
model_file: models/montana/ravalli/models-by-gers/7f690847-f64a-45f7-9fff-1b405a994ef1.gltf
index: models/montana/ravalli/index.yaml
---

# 100004710 — McCrossin, James, Cabin

1237 MT 93 S., Hamilton, Ravalli County, Montana.

Status **finished**. GERS `7f690847-f64a-45f7-9fff-1b405a994ef1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100004710.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, two-room log building
- measures 26 feet long, north-south, and 20 feet wide, east-west
- gable roof exhibiting eight-foot gable extensions over the north and south elevations
- hand-hewn, peeled, western larch logs
- logs are assembled using saddle-notching, occasionally referred to as Swedish notch
- gaps filled with split hand-cut poles overlain with daubing

## Footprint mismatch

Oversized: Overture polygon 12.0x8.0m vs text walls 26x20ft (7.92x6.10m); evidently traces roof extensions/deck. Evidence form sculpted: walls 7.92x6.10, roof 12.8m total with 2.44m extensions both ends slightly exceeding footprint ends, roof width 6.9m inside footprint width.

## Gaps

- Photos PDF fetch returned NPS 'Unknown Asset' PNG placeholder (not a PDF, viewed); TEXT-ONLY sculpt from S7 + photo log, no building photo seen
- Heights estimated (eave 3.0 near Overture ML 3.12, ridge 5.35, chimney 5.9); no height in text
- Extension support posts inferred from style discussion (log rafters); text does not explicitly state posts on this cabin
- Door/window positions within each elevation interpreted; counts per text exact (door+window N&S, 2 E, 1 W)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
