---
nrhp_ref: '74001713'
nrhp_refs_all:
- '74001713'
name: St. Patrick's Roman Catholic Church and Rectory
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1635 NW 19th Ave.
gers_id: 7875038b-ce7c-4f4f-91f6-44552baa69cb
status: held
publishable: false
held_reason: Footprint covers church only (502m2, 33.7x19.9m vs text 120x65ft church); contributing rectory
  (25x50ft, 5ft south) has no footprint in this GERS - rematch/add rectory footprint before publishing
  as complete listing
lon: -122.691072
lat: 45.5347318
eave_height_m: 10.4
total_height_m: 23.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001713.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001713.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001713
quality:
  verdict: held
  held_reason: Footprint covers church only (502m2, 33.7x19.9m vs text 120x65ft church); contributing
    rectory (25x50ft, 5ft south) has no footprint in this GERS - rematch/add rectory footprint before
    publishing as complete listing
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: church footprint plausible; rectory missing
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **held independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/74001713.py
model_file: models/oregon/multnomah/models-by-gers/7875038b-ce7c-4f4f-91f6-44552baa69cb.gltf
index: models/oregon/multnomah/index.yaml
---

# 74001713 — St. Patrick's Roman Catholic Church and Rectory

1635 NW 19th Ave., Portland, Multnomah County, Oregon.

Status **held** — held: Footprint covers church only (502m2, 33.7x19.9m vs text 120x65ft church); contributing rectory (25x50ft, 5ft south) has no footprint in this GERS - rematch/add rectory footprint before publishing as complete listing. GERS `7875038b-ce7c-4f4f-91f6-44552baa69cb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001713.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

church footprint plausible; rectory missing

## Gaps

- HELD: footprint is church only; contributing rectory absent from footprint, not fabricated at guessed offset. Portico removed 1960, not modelled.

## Judge / review summary

Review verdicts: Verdict: **held independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001713 St. Patrick's Roman Catholic Church and Rectory, Portland — REVIEW**

Status: **held**
Evidence: Cache Text read + Photo viewed. Cruciform rough-basalt church ca120x65ft, ca40ft, dome/spire ca35ft above ridge, Ionic pilasters, tall stained windows, tin hip roof/dome, octagonal drum, pedimented ends, cross. Rectory 1888 25x50ft shingle/hipped, ca5ft south.
Iteration: Render1 pediments floating, cross detached. Render2 transept gable roofs under pediments, cross enlarged; church reads as photo.
Gaps/held: Footprint is church only; contributing rectory has no footprint in this GERS and was not fabricated at a guessed offset. Rematch/add rectory footprint before publishing as complete listing. Portico removed 1960, not modelled.
Script: `pipeline/manual/74001713.py` · Renders: render1/render2

### Independent review (iteration 3, reviewer did not sculpt)
Verdict: **held**
Findings: Cache Text (7pp) read + Photos viewed (south elevation scaffolded dome; dome close-up with louvered round openings and cross). Largest discrepancies: drum openings protruding blocks; no dome louver openings; clerestory missing; transept/east pilasters missing. Held reason verified: footprint 33.7x19.9m is church only vs text 120x65ft church plus 25x50ft rectory 5ft south with no footprint in this GERS.
Render3 fixes: drum openings inset/smaller; 8 louvered dome insets; clerestory openings aligned over nave windows; transept-end and east pilasters. Render3 viewed. Verdict HELD preserved (machine-readable) - do not publish as complete listing until rectory footprint rematched/added; portico removed 1960 correctly absent.
Script rerun as iteration 3; render3 viewed. Renders: render1/render2/render3
