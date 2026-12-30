---
nrhp_ref: '13000397'
nrhp_refs_all:
- '13000397'
name: Soderberg, Peter and Bertha, House
state: oregon
county: Marion
county_slug: marion
city: Silverton
address: 1106 Pine St.
gers_id: 0e15ec37-a1a0-47e9-9da9-d4b62dc2a9b5
status: finished
publishable: true
held_reason: null
lon: -122.79346572857142
lat: 45.013015214285716
eave_height_m: 3.8
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000397.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000397.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000397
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
source_script: pipeline/manual/13000397.py
model_file: models/oregon/marion/models-by-gers/0e15ec37-a1a0-47e9-9da9-d4b62dc2a9b5.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.79346572857142
  lat: 45.013015214285716
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000011b7f935c8b25ec0921bea1ca88146407cb207ffc7b25ec0739aaa20ab814640c4509841c6b25ec043bae9e0aa8146401205e918c6b25ec0489ffb17ad814640ec7b1eedc9b25ec0609912a4ad81464033ccbf4ccab25ec07a354069a881464011b7f935c8b25ec0921bea1ca8814640
  bbox:
  - -122.7935974
  - 45.0129429
  - -122.7933409
  - 45.0131116
  index_anchor_offset_m: 5.63
---

# 13000397 — Soderberg, Peter and Bertha, House

1106 Pine St., Silverton, Marion County, Oregon.

Status **finished**. GERS `0e15ec37-a1a0-47e9-9da9-d4b62dc2a9b5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000397.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**13000397 — Soderberg, Peter and Bertha, House, Silverton**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/13000397-Text.pdf` with embedded photos (separate Photos PDF absent/stub); exterior photo pages viewed. Section 7 read; exterior photos viewed.

Evidence: Sec7+embedded photos: 1.5st Craftsman bungalow faces south Pine, side gable wide eaves knee braces, full-width front porch roof kick-out, broad shed dormer south, coved shiplap/drop siding shingle gables water-table; photos white house porch

Model: bespoke script `pipeline/manual/13000397.py`, rooted in Overture footprint 243 m2, GERS `0e15ec37-a1a0-47e9-9da9-d4b62dc2a9b5`, front outward azimuth 186 deg, eave 3.8 m, total 7.0 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/0e15ec37-a1a0-47e9-9da9-d4b62dc2a9b5/` (metadata.json + model.gltf only, 79256 bytes, sha256 f412f32b832c79dd…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/13000397-Text.pdf`), nomination Text PDF with embedded photos, exterior photo pages viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: small dormer vs broad south shed dormer + full-width porch kick-out in photo; removed small dormer, added broad shed dormer box/glass + porch kick-out band. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/0e15ec37-a1a0-47e9-9da9-d4b62dc2a9b5/` metadata.json + model.gltf only (80249 bytes, sha256 3bfbb262b414…). No manifest/sculpt-progress updated, no publishing.
