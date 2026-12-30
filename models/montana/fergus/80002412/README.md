---
nrhp_ref: '80002412'
nrhp_refs_all:
- '80002412'
name: Culver Studio
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 212 5th Ave.
gers_id: f6576a7b-257d-48bd-be4e-52b044282e6a
status: finished
publishable: true
held_reason: null
lon: -109.42919922000002
lat: 47.06375656
eave_height_m: 7.3
total_height_m: 8.07
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002412.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002412.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002412
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Independent review recorded in judge_summary but no verdict or rubric scores; sculpting package verdict UNJUDGED (no JUDGE.md). Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: Footprint 19.8 x 9.8m (195 m2, ML+OSM), 22.2m from NRHP point but road-name match
    5th Ave; size plausible for studio+rear quarters merged. Height mismatch flagged above.
  gaps_count: 4
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80002412.py
model_file: models/montana/fergus/models-by-gers/f6576a7b-257d-48bd-be4e-52b044282e6a.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.42919922000002
  lat: 47.06375656
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000092d2c7d7795b5bc08051387128884740636b6c65785b5bc06f62484e26884740239f573c755b5bc07fa724462a8847405206b3ae765b5bc0909614692c88474092d2c7d7795b5bc08051387128884740
  bbox:
  - -109.4293117
  - 47.063669
  - -109.4290305
  - 47.0638553
  index_anchor_offset_m: 34.13
---

# 80002412 — Culver Studio

212 5th Ave., Lewistown, Fergus County, Montana.

Status **finished**. GERS `f6576a7b-257d-48bd-be4e-52b044282e6a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002412.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 19.8 x 9.8m (195 m2, ML+OSM), 22.2m from NRHP point but road-name match 5th Ave; size plausible for studio+rear quarters merged. Height mismatch flagged above.

## Gaps

- Rear interconnected wooden living quarters not separable in footprint - excluded
- Daylight printing hoods, transom covers, sign lettering not modeled (sign field only)
- Camera-room / stair placement inferred from Photos p.1; exact bays unverified
- Brick colour estimated from B/W photos (text: brick, sandstone trim)

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80002412 Culver Studio - manual review**

Sources actually read/viewed: Text S7; Photos pp.1 (front looking south),3 (sign side looking north).
Nomination Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002412.pdf
Nomination Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002412.pdf
Script: pipeline/manual/80002412.py (bespoke; _batch2_builder footprint-rooted)
Renders: render1, render2 ()

### Render vs photo iteration
Render1: sign panel covered upper windows, stair slab pale/floating. Render2 (az120 front+camera room): sign shrunk/raised to upper wall, stair darkened. Flat roof + corbel band, arched openings both floors, glass camera room match photos. Some openings partially painter-occluded in render; geometry offsets verified in script. Overture height 4.22m rejected for 2-story form.

Remaining gaps/mismatch: see bestModel.gaps and bestModel.footprintMismatch in
models/montana/by-gers/<gers>/metadata.json. Colours estimated where photos are
B/W and text is silent. No photo textures, no generic generator.

### Independent review (render3) — FIXED/PASS

Render2 front had 3+3 windows (text/photos: 2 windows + door per floor, balcony door above), sign field small/detached, camera room a 5.2x3x2.9m dark block, stair a detached vertical stringer. Fixed front bays, enlarged sign field on upper rear half of SE side with bays toward front corner (Photo p.3), camera room shrunk to low glazed lean-to on NW side, stair rebuilt as inclined slab to enclosed upper entry on posts (Photo p.1), daylight glass. Render3 (az20, sign side). Rear living quarters still excluded/labeled.
Renders: render3 added; metadata iterations/renders/bytes updated by rerun.
