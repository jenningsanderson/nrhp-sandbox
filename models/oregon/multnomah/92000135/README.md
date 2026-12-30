---
nrhp_ref: '92000135'
nrhp_refs_all:
- '92000135'
name: Turner, Frederick, Fourplex
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1430 NE. Twentysecond Ave.
gers_id: 720b44ff-1b0d-47f7-b2c8-8021a6f2759c
status: finished
publishable: true
held_reason: null
lon: -122.64272788571428
lat: 45.53336812857143
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000135.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000135.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000135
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
source_script: pipeline/manual/92000135.py
model_file: models/oregon/multnomah/models-by-gers/720b44ff-1b0d-47f7-b2c8-8021a6f2759c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64272788571428
  lat: 45.53336812857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000f31b261a24a95ec03445251a49c446406b7d361724a95ec07fc74b9242c44640b3f0506f21a95ec03d06d09442c44640bfb5132521a95ec03d06d09442c44640bfb5132521a95ec008ab56cb42c446404854032821a95ec08743801d49c44640f31b261a24a95ec03445251a49c44640
  bbox:
  - -122.6428285
  - 45.5332816
  - -122.642648
  - 45.5334813
  index_anchor_offset_m: 2.0
---

# 92000135 — Turner, Frederick, Fourplex

1430 NE. Twentysecond Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `720b44ff-1b0d-47f7-b2c8-8021a6f2759c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000135.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92000135 — Turner, Frederick, Fourplex, Portland**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/92000135-Text.pdf` + Photos `conflation/oregon/cache/92000135-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: Tudor fourplex 1928 west front, multi-hip shingle roof two brick chimneys, stucco mock half-timber + lap siding, gabled wall dormer bargeboard leaded casements oriel entry striped awnings, SE garage flat roof red tile pent; photos half-timber dormer

Model: bespoke script `pipeline/manual/92000135.py`, rooted in Overture footprint 311 m2, GERS `720b44ff-1b0d-47f7-b2c8-8021a6f2759c`, front outward azimuth 270 deg, eave 7.0 m, total 10.4 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/720b44ff-1b0d-47f7-b2c8-8021a6f2759c/` (metadata.json + model.gltf only, 130843 bytes, sha256 a80cf343722df2f2…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/92000135-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: pediment vs gabled wall dormer/half-timber + striped awnings/oriel; removed pediment, added half-timber dormer panel, awnings, oriel emphasis. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/720b44ff-1b0d-47f7-b2c8-8021a6f2759c/` metadata.json + model.gltf only (132155 bytes, sha256 58ef9686e517…). No manifest/sculpt-progress updated, no publishing.
