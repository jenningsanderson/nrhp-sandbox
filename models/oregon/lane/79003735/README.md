---
nrhp_ref: '79003735'
nrhp_refs_all:
- '79003735'
name: Schaefers Building
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1001 Willamette St.
gers_id: 70a80fe8-a538-48bf-846b-633ef57e15a0
status: finished
publishable: true
held_reason: null
lon: -123.09241803333333
lat: 44.04864325
eave_height_m: 8.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003735.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003735.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003735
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
source_script: pipeline/manual/79003735.py
model_file: models/oregon/lane/models-by-gers/70a80fe8-a538-48bf-846b-633ef57e15a0.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09241803333333
  lat: 44.04864325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000b0726891edc55ec0b2d991ea3b064640aa567089edc55ec0f07fec9a350646400393c08be3c55ec0df420d95350646405cad1397e3c55ec088e41a553c064640e09ae040edc55ec0b768b74c3c064640b0726891edc55ec0b2d991ea3b064640
  bbox:
  - -123.092625
  - 44.0485102
  - -123.0920133
  - 44.0487162
  index_anchor_offset_m: 8.85
---

# 79003735 — Schaefers Building

1001 Willamette St., Eugene, Lane County, Oregon.

Status **finished**. GERS `70a80fe8-a538-48bf-846b-633ef57e15a0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79003735.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79003735 — Schaefers Building, Eugene**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/79003735-Text.pdf` + Photos `conflation/oregon/cache/79003735-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: 2st commercial c80x160ft bevel NW corner, pale yellow-orange pressed brick piers 11 north/5 west bays, chevrons cast-concrete arched bands tripartite windows, broken zigzag parapet, stepped-arch storefronts

Model: bespoke script `pipeline/manual/79003735.py`, rooted in Overture footprint 1111 m2, GERS `70a80fe8-a538-48bf-846b-633ef57e15a0`, front outward azimuth 360 deg, eave 8.6 m, total 9.8 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/70a80fe8-a538-48bf-846b-633ef57e15a0/` (metadata.json + model.gltf only, 413682 bytes, sha256 f5d14a77effc383c…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/79003735-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: crests+crenellation+full-height columns with entablature triple-counted broken zigzag parapet/piers; removed crests, kept single crenellated parapet, pier strips instead of columns. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/70a80fe8-a538-48bf-846b-633ef57e15a0/` metadata.json + model.gltf only (366125 bytes, sha256 703b1a21708b…). No manifest/sculpt-progress updated, no publishing.
