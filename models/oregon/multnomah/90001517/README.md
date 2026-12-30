---
nrhp_ref: '90001517'
nrhp_refs_all:
- '90001517'
name: Posey, John V. G., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 02107 SW Greenwood Rd.
gers_id: 987081b0-00b4-4ab7-a08b-f454a09e84dd
status: finished
publishable: true
held_reason: null
lon: -122.65725937692308
lat: 45.43646207692307
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001517.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001517.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001517
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/90001517.py
model_file: models/oregon/multnomah/models-by-gers/987081b0-00b4-4ab7-a08b-f454a09e84dd.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65725937692308
  lat: 45.43646207692307
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000009e16725b11aa5ec066bcadf4dab746408d1079260faa5ec0d2a0b2abdab746402ec324010faa5ec0d685c4e2dcb746406346787b10aa5ec024ad4214ddb746408c97135910aa5ec0eda7b51fdfb74640703f85c80eaa5ec0e141b3ebdeb74640b7eee6a90eaa5ec0f8d96dbce0b7464069a78bb910aa5ec0a5373701e1b74640bc60cb8610aa5ec0f1f62004e4b74640e507533912aa5ec0e51a553ce4b746405c4fbeea12aa5ec08b98c8bbd9b74640b06a5a7311aa5ec0d230218bd9b746409e16725b11aa5ec066bcadf4dab74640
  bbox:
  - -122.6574046
  - 45.4363264
  - -122.657145
  - 45.4366527
  index_anchor_offset_m: 4.73
---

# 90001517 — Posey, John V. G., House

02107 SW Greenwood Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `987081b0-00b4-4ab7-a08b-f454a09e84dd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001517.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001517 — Posey, John V. G., House, Portland**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/90001517-Text.pdf` + Photos `conflation/oregon/cache/90001517-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: Colonial estate 1925 2st brick lower white cedar-shake upper black shutters, belt/jetty pendants, multi-pane sash half-round gable windows, three wide chimneys, recessed west entry three-sided oriel; photos long white facade brick chimney

Model: bespoke script `pipeline/manual/90001517.py`, rooted in Overture footprint 435 m2, GERS `987081b0-00b4-4ab7-a08b-f454a09e84dd`, front outward azimuth 275 deg, eave 6.6 m, total 9.8 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/987081b0-00b4-4ab7-a08b-f454a09e84dd/` (metadata.json + model.gltf only, 212752 bytes, sha256 db579fa5dc4d854e…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/90001517-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: lower story grey stone vs brick lower/white shake upper in photo/Sec7; recoloured lower band brick, black shutters kept, half-round gable windows added. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/987081b0-00b4-4ab7-a08b-f454a09e84dd/` metadata.json + model.gltf only (215057 bytes, sha256 4bec9fc3fd28…). No manifest/sculpt-progress updated, no publishing.
