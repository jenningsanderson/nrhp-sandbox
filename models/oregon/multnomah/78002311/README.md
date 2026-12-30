---
nrhp_ref: '78002311'
nrhp_refs_all:
- '78002311'
name: Doernbecher, Frank Silas, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2323 NE Tillamook St.
gers_id: 4bd0eb6e-6030-403c-86be-7bf9789944bb
status: finished
publishable: true
held_reason: null
lon: -122.64159006363637
lat: 45.53770466363637
eave_height_m: 7.5
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002311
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
source_script: pipeline/manual/78002311.py
model_file: models/oregon/multnomah/models-by-gers/4bd0eb6e-6030-403c-86be-7bf9789944bb.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64159006363637
  lat: 45.53770466363637
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000006ab3fb9f0da95ec00b2eb18dd3c4464016c6713b0fa95ec04cef2c8bd3c4464040451f3d0fa95ec04b732b84d5c446409e16725b11a95ec0f874d080d5c44640d3b6065b11a95ec05ecaafd5d4c44640f0259efd12a95ec09f8b2bd3d4c446409d2743fa12a95ec0c5872359d1c44640166a4df30ea95ec06b84d95fd1c44640ab2924f40ea95ec0d0d38041d2c44640d5f3249f0da95ec0fa522e43d2c446406ab3fb9f0da95ec00b2eb18dd3c44640
  bbox:
  - -122.6417841
  - 45.5376388
  - -122.6414564
  - 45.537766
  index_anchor_offset_m: 3.1
---

# 78002311 — Doernbecher, Frank Silas, House

2323 NE Tillamook St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `4bd0eb6e-6030-403c-86be-7bf9789944bb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002311.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002311 — Doernbecher, Frank Silas, House (Portland, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: c1903 Tudor Revival 2.5st mansion, cedar shingle walls, stucco/half-timber gables, hip roof with gablets/dormers bell-cast eaves, S main facade, porte-cochere/entrance porch, massive brick chimneys, leaded panes; photos viewed

Model: Overture footprint/GERS `4bd0eb6e-6030-403c-86be-7bf9789944bb` roots shape/orientation/size; eave 7.5 m, total 11.5 m; model bbox approx 26.1 x 16.7 m plan, 11.5 m high. Packet `models/oregon/by-gers/4bd0eb6e-6030-403c-86be-7bf9789944bb/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/78002311.py`, render1, render2, `models/oregon/by-gers/4bd0eb6e-6030-403c-86be-7bf9789944bb/model.gltf`, `models/oregon/by-gers/4bd0eb6e-6030-403c-86be-7bf9789944bb/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: porte-cochere widened/deepened, fourth dormer, bay added per photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
