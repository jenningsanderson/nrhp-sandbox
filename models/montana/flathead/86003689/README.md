---
nrhp_ref: '86003689'
nrhp_refs_all:
- '86003689'
name: Pass Creek Snowshoe Cabin
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Confluence of Waterton River and Pass Creek
gers_id: 59c17a82-8ef5-42e3-ad5a-de099bf16902
status: finished
publishable: true
held_reason: null
lon: -113.9072477
lat: 48.8960486
eave_height_m: 5.0
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003689.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003689.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003689
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Overture polygon 10.2x5.7m vs text 20x26ft (6.1x7.9m incl. porch): text dimensions
    override, model 7.9x6.1m centred in footprint along its long axis; footprint length overstates cabin
    by ~2.3m.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86003689.py
model_file: models/montana/flathead/models-by-gers/59c17a82-8ef5-42e3-ad5a-de099bf16902.gltf
index: models/montana/flathead/index.yaml
---

# 86003689 — Pass Creek Snowshoe Cabin

Confluence of Waterton River and Pass Creek, West Glacier, Flathead County, Montana.

Status **finished**. GERS `59c17a82-8ef5-42e3-ad5a-de099bf16902`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86003689.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, rectangular log cabin, measuring 20x26' including the porch
- gable roof with seven log purlins, a metal surface, and a metal stovepipe
- cabin logs are saddle notched, with cement and wood chinking
- roof extends to a full porch with tie beam on three posts
- windows are centered on the south, west, and north walls with wood and metal shutters
- wood entry is partially metal clad

## Footprint mismatch

Overture polygon 10.2x5.7m vs text 20x26ft (6.1x7.9m incl. porch): text dimensions override, model 7.9x6.1m centred in footprint along its long axis; footprint length overstates cabin by ~2.3m.

## Gaps

- Door placed east gable by elimination (windows S/W/N centered); exact door offset from photo
- Heights by photo proportion, no text dimensions
- Interior (pp.3,5) not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
