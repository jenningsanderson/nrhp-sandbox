---
nrhp_ref: '87001556'
nrhp_refs_all:
- '87001556'
name: Louise Home Hospital and Residence Hall
state: oregon
county: Multnomah
county_slug: multnomah
city: Gresham
address: 722 N.E. One Hundred and Sixty-second Ave.
gers_id: 30db8157-f530-41cc-95a7-594ab04c935d
status: finished
publishable: true
held_reason: null
lon: -122.49558802857142
lat: 45.52822401428572
eave_height_m: 8.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001556.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001556.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001556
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
source_script: pipeline/manual/87001556.py
model_file: models/oregon/multnomah/models-by-gers/30db8157-f530-41cc-95a7-594ab04c935d.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.49558802857142
  lat: 45.52822401428572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000150000008a558330b79f5ec0b2b38de497c346407874c872b79f5ec04dd4772398c3464090b6966eb79f5ec059688c7b98c34640fc6c8901b79f5ec05f6d7b7198c34640e4ce96bdb69f5ec0fc9419259ec3464043780f2bb79f5ec0f78f2a2f9ec34640905a7226b79f5ec0501dab949ec346402bda1ce7b69f5ec08b074ac09ec346405ba3d414b79f5ec0a90650429fc34640c0f8b369b69f5ec00eccc0b79fc34640c659c7a7b69f5ec025f4e967a0c34640fc89ca86b59f5ec0ef50b92ea1c34640a92caf01b69f5ec05f62878ca2c3464037853a51b79f5ec054162aa4a1c34640251a4927b79f5ec0c5d10b2da1c34640fa77222dba9f5ec0d85cda159fc346402f432d17bb9f5ec06112d32a9fc346400b3c9c65bb9f5ec076dd5b9198c346400c8453d5ba9f5ec029e4ef8398c34640723e2b1fb89f5ec0186bc9f495c346408a558330b79f5ec0b2b38de497c34640
  bbox:
  - -122.4958128
  - 45.5280138
  - -122.4954545
  - 45.5283981
  index_anchor_offset_m: 8.17
---

# 87001556 — Louise Home Hospital and Residence Hall

722 N.E. One Hundred and Sixty-second Ave., Gresham, Multnomah County, Oregon.

Status **finished**. GERS `30db8157-f530-41cc-95a7-594ab04c935d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001556.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001556 — Louise Home Hospital and Residence Hall, Gresham**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/87001556-Text.pdf` + Photos `conflation/oregon/cache/87001556-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: 2.5st brick Georgian Revival 1927 modified V/U wings at 45deg, hipped roof dormers, concrete basement, oriented west; aerial/photo brick hip mass regular sash

Model: bespoke script `pipeline/manual/87001556.py`, rooted in Overture footprint 639 m2, GERS `30db8157-f530-41cc-95a7-594ab04c935d`, front outward azimuth 274 deg, eave 8.2 m, total 11.4 m, 3 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/30db8157-f530-41cc-95a7-594ab04c935d/` (metadata.json + model.gltf only, 300522 bytes, sha256 4d19f0292c893a17…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/87001556-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: string course dividing stories and entrance steps/fanlight missing; added continuous string course, stone steps and arched fanlight panel (Sec7). Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/30db8157-f530-41cc-95a7-594ab04c935d/` metadata.json + model.gltf only (312621 bytes, sha256 475fbc5d42c3…). No manifest/sculpt-progress updated, no publishing.
