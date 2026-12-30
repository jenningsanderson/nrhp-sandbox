---
nrhp_ref: '10000520'
nrhp_refs_all:
- '10000520'
name: Reed and Bowles Trading Post
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: Joyland Rd
gers_id: 74f0bff0-e801-4daf-a503-c78b2520a82f
status: finished
publishable: true
held_reason: null
lon: -109.45690353999998
lat: 47.08791928
eave_height_m: 2.6
total_height_m: 3.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000520.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000520.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000520
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Independent review recorded in judge_summary but no verdict or rubric scores; sculpting package verdict UNJUDGED (no JUDGE.md). Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: Footprint 10.5 x 8.1m (84 m2, ML), 3.2m from NRHP point; plausible for two-section
    cabin. No nomination plan dimensions given.
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/10000520.py
model_file: models/montana/fergus/models-by-gers/74f0bff0-e801-4daf-a503-c78b2520a82f.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.45690353999998
  lat: 47.08791928
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000c23baf673e5d5bc0f6e34059428b4740bcc0f6dd3e5d5bc0daa8f34d3f8b47409f3a56293d5d5bc0f8657ad33e8b4740a5b50eb33c5d5bc07fe1f0dd418b4740c23baf673e5d5bc0f6e34059428b4740
  bbox:
  - -109.4569621
  - 47.0878548
  - -109.4568298
  - 47.0879623
  index_anchor_offset_m: 11.05
---

# 10000520 — Reed and Bowles Trading Post

Joyland Rd, Lewistown, Fergus County, Montana.

Status **finished**. GERS `74f0bff0-e801-4daf-a503-c78b2520a82f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/10000520.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 10.5 x 8.1m (84 m2, ML), 3.2m from NRHP point; plausible for two-section cabin. No nomination plan dimensions given.

## Gaps

- Photos PDF not digitized ('has not yet been digitized'); substitute photos embedded in nomination Text PDF pp.29-38 viewed and cited
- Stockade/other post cabins long gone - cabin only, per nomination
- Z-bracing, adze marks, dirt floor not modeled; log colour estimated (B/W)

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**10000520 Reed and Bowles Trading Post - manual review**

Sources actually read/viewed: Text S7; Photos PDF not digitized - substitute Text-PDF photos pp.29-34.
Nomination Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000520.pdf
Nomination Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000520.pdf
Script: pipeline/manual/10000520.py (bespoke; _batch2_builder footprint-rooted)
Renders: render1, render2 ()

### Render vs photo iteration
Render1: fan roof hip-like, opening bowtie artifact. Render2: true N-S gable prism, deeper opening offsets. East door flanked by sash, log courses/chink lines, purlin ends, channel post, north plaque match photos pp.29-32.

Remaining gaps/mismatch: see bestModel.gaps and bestModel.footprintMismatch in
models/montana/by-gers/<gers>/metadata.json. Colours estimated where photos are
B/W and text is silent. No photo textures, no generic generator.

### Independent review (render3) — FIXED/PASS

Render2 ridge 4.5m read steep vs low-pitch photos; south door was one of a pair at t=1/3, west infilled opening was glass. Ridge lowered to 3.65m (eave 2.6), south door moved to west end only, west infill is log-coloured panel, panel openings. Render3 (az60) vs Text-PDF p.29: east door flanked by sash, low board roof, log courses match.
Renders: render3 added; metadata iterations/renders/bytes updated by rerun.
