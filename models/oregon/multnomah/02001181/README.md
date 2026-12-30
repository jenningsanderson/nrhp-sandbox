---
nrhp_ref: 02001181
nrhp_refs_all:
- 02001181
name: Peterson, J.H., Machine Shop
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1626 NW Thruman St.
gers_id: 7b66ec1d-b131-4b95-b5ca-da3094af83c4
status: finished
publishable: true
held_reason: null
lon: -122.68826634
lat: 45.53547158
eave_height_m: 7.8
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001181.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001181.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001181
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
source_script: pipeline/manual/02001181.py
model_file: models/oregon/multnomah/models-by-gers/7b66ec1d-b131-4b95-b5ca-da3094af83c4.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68826634
  lat: 45.53547158
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000008effa7870dac5ec0617ce24a87c44640a7052ffa0aac5ec0c1b22d5e87c4464095f661180bac5ec034b10ae58ec44640b2906fa50dac5ec040bbe8d08ec446408effa7870dac5ec0617ce24a87c44640
  bbox:
  - -122.6883329
  - 45.5353788
  - -122.68817
  - 45.5356108
  index_anchor_offset_m: 2.81
---

# 02001181 — Peterson, J.H., Machine Shop

1626 NW Thruman St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7b66ec1d-b131-4b95-b5ca-da3094af83c4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02001181.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02001181 — Peterson, J.H., Machine Shop, Portland**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/02001181-Text.pdf` + Photos `conflation/oregon/cache/02001181-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: brick machine shop 1913 40x85ft 1st c30ft front, Flemish bond red/clinker, symmetric two-stepped parapet round radial window, garage door paired 4/4 windows entry, low gable skylights sidewalls, two chimneys

Model: bespoke script `pipeline/manual/02001181.py`, rooted in Overture footprint 310 m2, GERS `7b66ec1d-b131-4b95-b5ca-da3094af83c4`, front outward azimuth 359 deg, eave 7.8 m, total 9.1 m, 1 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/7b66ec1d-b131-4b95-b5ca-da3094af83c4/` (metadata.json + model.gltf only, 40300 bytes, sha256 388f4cc2f9be9a53…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/02001181-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: duplicated crests read as crenellation; Sec7 two-stepped parapet + round radial window. Removed second crest row, added stepped centrepiece + round-window panel, skylight boxes. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/7b66ec1d-b131-4b95-b5ca-da3094af83c4/` metadata.json + model.gltf only (38562 bytes, sha256 951fb677dafa…). No manifest/sculpt-progress updated, no publishing.
