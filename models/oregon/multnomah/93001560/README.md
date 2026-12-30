---
nrhp_ref: '93001560'
nrhp_refs_all:
- '93001560'
name: Telegram Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1101 SW. Washington St.
gers_id: ec301883-47e6-4603-8a63-cf77bb97101b
status: finished
publishable: true
held_reason: null
lon: -122.68265581666667
lat: 45.521938750000004
eave_height_m: 12
total_height_m: 24
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001560.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001560.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001560
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93001560.py
model_file: models/oregon/multnomah/models-by-gers/ec301883-47e6-4603-8a63-cf77bb97101b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68265581666667
  lat: 45.521938750000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000c00000050189469b4ab5ec01bfa8271cbc2464053b70e69afab5ec087d052c3c8c24640fad005f5adab5ec0810de3c9c9c2464084020011acab5ec04e57c1b9d0c2464006370829aeab5ec07d4befd1d1c2464006651a4daeab5ec0d0910145d1c2464047938b31b0ab5ec04d518946d2c24640b2a5a20cb0ab5ec07c8d6eced2c24640222a9ec4b1ab5ec0c99a47b4d3c246403f6b2343b3ab5ec01f97dd38cec24640ecdff599b3ab5ec0ae7fd767cec2464050189469b4ab5ec01bfa8271cbc24640
  bbox:
  - -122.6828865
  - 45.5217518
  - -122.6823771
  - 45.5220857
  index_anchor_offset_m: 3.66
---

# 93001560 — Telegram Building

1101 SW. Washington St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `ec301883-47e6-4603-8a63-cf77bb97101b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001560.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001560 — Telegram Building (Portland, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1922 Georgian Colonial 3st, 100x100ft with 45deg chamfered SE corner entrance, red brick, white terra-cotta arch/belt/cornice/balustrade, clock tower with octagonal white cupola over corner; photos viewed

Model: Overture footprint/GERS `ec301883-47e6-4603-8a63-cf77bb97101b` roots shape/orientation/size; eave 12 m, total 22 m; model bbox approx 40.1 x 37.3 m plan, 22.0 m high. Packet `models/oregon/by-gers/ec301883-47e6-4603-8a63-cf77bb97101b/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/93001560.py`, render1, render2, `models/oregon/by-gers/ec301883-47e6-4603-8a63-cf77bb97101b/model.gltf`, `models/oregon/by-gers/ec301883-47e6-4603-8a63-cf77bb97101b/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: clock tower/cupola raised (TOTAL 22->24), clock face added over chamfered corner. Regenerated bespoke script (no procedural generator), render3 saved: render3.
