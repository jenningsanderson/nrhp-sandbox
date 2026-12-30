---
nrhp_ref: '13000806'
nrhp_refs_all:
- '13000806'
name: Enterprise Public Library
state: oregon
county: Wallowa
county_slug: wallowa
city: Enterprise
address: 101 NE. 1st St.
gers_id: a7437a8f-18ee-4d9e-a2c6-d51b0d5062b5
status: finished
publishable: true
held_reason: null
lon: -117.27603446153846
lat: 45.42577557692308
eave_height_m: 6.5
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000806.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000806.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000806
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/13000806.py
model_file: models/oregon/wallowa/models-by-gers/a7437a8f-18ee-4d9e-a2c6-d51b0d5062b5.gltf
index: models/oregon/wallowa/index.yaml
anchor:
  lon: -117.27603446153846
  lat: 45.42577557692308
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000000289dcc2a9515dc0234910ae80b64640fc83edcca9515dc04070f0e082b64640257090b5ab515dc00ab952cf82b64640611514abab515dc00cd92f8e80b64640d8d248f0ab515dc04d9aab8b80b646403df779e7ab515dc04811be9c7eb646409ca38e8eab515dc09b0f19a07eb64640cc272b86ab515dc0612bb2e77cb64640a35291afa9515dc0022379f87cb646403e2e60b8a9515dc0d7f9b7cb7eb64640f165a208a9515dc07ef66dd27eb646408c417111a9515dc03586efb380b646400289dcc2a9515dc0234910ae80b64640
  bbox:
  - -117.2761193
  - 45.4256868
  - -117.275942
  - 45.4258691
  index_anchor_offset_m: 0.53
---

# 13000806 — Enterprise Public Library

101 NE. 1st St., Enterprise, Wallowa County, Oregon.

Status **finished**. GERS `a7437a8f-18ee-4d9e-a2c6-d51b0d5062b5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000806.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Separate Photos PDF not digitized; embedded Text photos viewed
- Unseen elevations inferred plain from footprint; secondary bay rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**13000806 — Enterprise Public Library (Enterprise, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1914 Classical Revival Carnegie library, cross plan, red brick, raised basement, central projecting W bay with pediment/nameplate, grouped 1/1 sash, hip roof (site plan/photos embedded in Text); Photos PDF not digitized

Model: Overture footprint/GERS `a7437a8f-18ee-4d9e-a2c6-d51b0d5062b5` roots shape/orientation/size; eave 6.5 m, total 9.5 m; model bbox approx 14.5 x 20.7 m plan, 9.5 m high. Packet `models/oregon/by-gers/a7437a8f-18ee-4d9e-a2c6-d51b0d5062b5/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Separate Photos PDF not digitized; embedded Text photos viewed; Unseen elevations inferred plain from footprint; secondary bay rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/13000806.py`, render1, render2, `models/oregon/by-gers/a7437a8f-18ee-4d9e-a2c6-d51b0d5062b5/model.gltf`, `models/oregon/by-gers/a7437a8f-18ee-4d9e-a2c6-d51b0d5062b5/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and embedded nomination photos in Text PDF viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: hip lowered (TOTAL 9.5->8.8), projecting central W bay + wider pediment/nameplate added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
