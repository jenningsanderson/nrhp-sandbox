---
nrhp_ref: '87001811'
nrhp_refs_all:
- '87001811'
name: Graf Building
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 219--221 W. Arthur
gers_id: 7104fe43-08ba-400c-98bc-4ae446a816ca
status: finished
publishable: true
held_reason: null
lon: -111.0413793
lat: 45.6683716
eave_height_m: 4.46
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001811.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001811.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001811
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: footprint main rectangle 19.8x7.6m incl. garage ends fits; vestibule/steps
    protrusion asymmetric (u-2.3..4.0) - modelled centred vestibule u-2.2..2.2 with steps/rails to v-6.25;
    asymmetry likely steps/rails tracing.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001811.py
model_file: models/montana/gallatin/models-by-gers/7104fe43-08ba-400c-98bc-4ae446a816ca.gltf
index: models/montana/gallatin/index.yaml
---

# 87001811 — Graf Building

219--221 W. Arthur, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `7104fe43-08ba-400c-98bc-4ae446a816ca`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001811.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- detached, two-story, double family residence has a square plan with flat-roofed attached garages to either side
- frame construction is finished in stucco
- front entrance vestibule protrudes from the main facade and features a pair of entrances and a balcony on the roof of the entry vestibules
- two porthole windows above the balcony as well as porthole windows in the two entrance doors
- Triple curved pipe railings extend up the concrete steps to each entrance
- pure, block masses, smooth white wall surfaces, corner windows, porthole windows, and pipe railings

## Footprint mismatch

Minor: footprint main rectangle 19.8x7.6m incl. garage ends fits; vestibule/steps protrusion asymmetric (u-2.3..4.0) - modelled centred vestibule u-2.2..2.2 with steps/rails to v-6.25; asymmetry likely steps/rails tracing.

## Gaps

- Right unit/garage tree-obscured in photo; mirrored from left unit + text
- ML height 4.46m rejected for 2 stories; parapet 6.6m estimated
- Plastic shutters modelled dark; placement random per text
- Rear fenestration inferred

## Judge / review summary

_No judge/review summary recorded in index.yaml._
