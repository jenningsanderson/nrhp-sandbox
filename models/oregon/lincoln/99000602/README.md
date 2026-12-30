---
nrhp_ref: '99000602'
nrhp_refs_all:
- '99000602'
name: Pacific Spruce Saw Mill Tenant Houses
state: oregon
county: Lincoln
county_slug: lincoln
city: Toledo
address: 146, 162, 178, and 192 NE Sixth St.
gers_id: 3cb32198-0d40-4590-aca6-9aa1adb4e710
status: held
publishable: false
held_reason: Four-cottage ensemble; footprint is one cottage fragment only, needs multi-packet/rematch
lon: -123.9383528
lat: 44.6250053
eave_height_m: 3.4
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000602.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000602.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000602
quality:
  verdict: held
  held_reason: Four-cottage ensemble; footprint is one cottage fragment only, needs multi-packet/rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-ensemble-fragment
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Four-cottage ensemble; footprint is one cottage fragment
    only, needs multi-packet/rematch | Verdict: held — held confirmed for rematch: Four-cottage ensemble;
    footprint is one cottage fragment only, needs multi-packet/rematch'
sculpt: sculpt.py
source_script: pipeline/manual/99000602.py
model_file: models/oregon/lincoln/models-by-gers/3cb32198-0d40-4590-aca6-9aa1adb4e710.gltf
index: models/oregon/lincoln/index.yaml
---

# 99000602 — Pacific Spruce Saw Mill Tenant Houses

146, 162, 178, and 192 NE Sixth St., Toledo, Lincoln County, Oregon.

Status **held** — held: Four-cottage ensemble; footprint is one cottage fragment only, needs multi-packet/rematch. GERS `3cb32198-0d40-4590-aca6-9aa1adb4e710`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000602.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-ensemble-fragment

## Gaps

- Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade
- Render iteration x3 in REVIEW (incl. independent review); fine ornament as bands/blocks, no photo textures

## Judge / review summary

Review verdicts: Verdict: HELD — Four-cottage ensemble; footprint is one cottage fragment only, needs multi-packet/rematch | Verdict: held — held confirmed for rematch: Four-cottage ensemble; footprint is one cottage fragment only, needs multi-packet/rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000602 — Pacific Spruce Saw Mill Tenant Houses, Toledo**

Verdict: HELD — Four-cottage ensemble; footprint is one cottage fragment only, needs multi-packet/rematch

Source: NPS nomination Text `conflation/oregon/cache/99000602-Text.pdf` + Photos `conflation/oregon/cache/99000602-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: four c1920 cottages facing south, shiplap siding cornerboards, Arts&Crafts gable brackets, 6/1 windows, raised porches/stoops, c500sqft each; photo row of small gabled cottages

Model: bespoke script `pipeline/manual/99000602.py`, rooted in Overture footprint 164 m2, GERS `3cb32198-0d40-4590-aca6-9aa1adb4e710`, front outward azimuth 181 deg, eave 3.4 m, total 6.0 m, 1 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: footprint-ensemble-fragment.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/3cb32198-0d40-4590-aca6-9aa1adb4e710/` (metadata.json + model.gltf only, 58377 bytes, sha256 68d083b2590d25db…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: held — held confirmed for rematch: Four-cottage ensemble; footprint is one cottage fragment only, needs multi-packet/rematch
Source checked: Section 7 re-read (cache `conflation/oregon/cache/99000602-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: false pediment over cottage porch/front slope; removed, added raised porch steps + gable bracket panel. Held four-cottage ensemble fragment confirmed. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint-ensemble-fragment.
Packet: `models/oregon/by-gers/3cb32198-0d40-4590-aca6-9aa1adb4e710/` metadata.json + model.gltf only (58237 bytes, sha256 a4db4c16bc1e…). No manifest/sculpt-progress updated, no publishing.
