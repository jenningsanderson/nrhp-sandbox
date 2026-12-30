---
nrhp_ref: '100002598'
nrhp_refs_all:
- '100002598'
name: Wennerberg, John B., Barn
state: oregon
county: Yamhill
county_slug: yamhill
city: Carlton
address: 501 S Park St.
gers_id: e9de7ae2-7cde-48f4-af5f-996bfaa2c59b
status: finished
publishable: true
held_reason: null
lon: -123.17828377777778
lat: 45.290991999999996
eave_height_m: 5.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002598.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002598.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002598
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 387m2 vs 54x52ft barn (261m2); merges former
    outbuilding/breezeway mass, needs rematch | Verdict: held — held confirmed for rematch: Footprint
    387m2 vs 54x52ft barn (261m2); merges former outbuilding/breezeway mass, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/100002598.py
model_file: models/oregon/yamhill/models-by-gers/e9de7ae2-7cde-48f4-af5f-996bfaa2c59b.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.17828377777778
  lat: 45.290991999999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 0103000000010000000900000047e5266a69cb5ec0166bb8c83da546402fa3586e69cb5ec05e4bc8073da54640f03504c765cb5ec0bd5301f73ca5464037fc6eba65cb5ec0435376fa41a546408fab915d69cb5ec0e44a3d0b42a546407769c36169cb5ec0f7e978cc40a54640f33cb83b6bcb5ec0c765dcd440a54640c3b81b446bcb5ec0e6e61bd13da5464047e5266a69cb5ec0166bb8c83da54640
  bbox:
  - -123.178422
  - 45.290923
  - -123.178084
  - 45.291078
  index_anchor_offset_m: 3.83
---

# 100002598 — Wennerberg, John B., Barn

501 S Park St., Carlton, Yamhill County, Oregon.

Status **finished**. GERS `e9de7ae2-7cde-48f4-af5f-996bfaa2c59b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100002598.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- West strip not modelled; shared polygon split needed

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 387m2 vs 54x52ft barn (261m2); merges former outbuilding/breezeway mass, needs rematch | Verdict: held — held confirmed for rematch: Footprint 387m2 vs 54x52ft barn (261m2); merges former outbuilding/breezeway mass, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100002598 — Wennerberg, John B., Barn, Carlton**

Verdict: HELD — Footprint 387m2 vs 54x52ft barn (261m2); merges former outbuilding/breezeway mass, needs rematch

Source: NPS nomination Text `conflation/oregon/cache/100002598-Text.pdf` with embedded photos (separate Photos PDF absent/stub); exterior photo pages viewed. Section 7 read; exterior photos viewed.

Evidence: Sec7+embedded photos: Dutch/New England barn c1895 54x52ft steep metal gable, red drop siding/shiplap shingle lower fieldstone foundation boxed eaves, end sliding doors hayloft doors peak/second level; photos red steep barn rusty metal roof

Model: bespoke script `pipeline/manual/100002598.py`, rooted in Overture footprint 387 m2, GERS `e9de7ae2-7cde-48f4-af5f-996bfaa2c59b`, front outward azimuth 181 deg, eave 5.4 m, total 11.0 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: footprint-oversize-merged.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/e9de7ae2-7cde-48f4-af5f-996bfaa2c59b/` (metadata.json + model.gltf only, 61591 bytes, sha256 40291d7093a4e1ad…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: held — held confirmed for rematch: Footprint 387m2 vs 54x52ft barn (261m2); merges former outbuilding/breezeway mass, needs rematch
Source checked: Section 7 re-read (cache `conflation/oregon/cache/100002598-Text.pdf`), nomination Text PDF with embedded photos, exterior photo pages viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: doors on long side vs end-opening Dutch barn; added gable-end sliding/hayloft door panels on front gable reading, boxed eave band. Held merged outbuilding/breezeway confirmed. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint-oversize-merged.
Packet: `models/oregon/by-gers/e9de7ae2-7cde-48f4-af5f-996bfaa2c59b/` metadata.json + model.gltf only (69308 bytes, sha256 41383410fcb4…). No manifest/sculpt-progress updated, no publishing.
