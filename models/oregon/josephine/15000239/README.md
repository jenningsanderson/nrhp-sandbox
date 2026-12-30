---
nrhp_ref: '15000239'
nrhp_refs_all:
- '15000239'
name: Lippincott, William J. and Sarah Wagner, House
state: oregon
county: Josephine
county_slug: josephine
city: Williams
address: 14601 Watergap Rd.
gers_id: 9c6116c0-28ec-42c5-915a-106ef8d33805
status: finished
publishable: true
held_reason: null
lon: -123.26136272727273
lat: 42.274032363636366
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000239.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000239.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000239
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint 568m2 (~6114sqft) larger than 4600sqft house; likely deck/daylight-basement
    projection retained in footprint walls, Little House not evidenced as merged in photo/footprint
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/15000239.py
model_file: models/oregon/josephine/models-by-gers/9c6116c0-28ec-42c5-915a-106ef8d33805.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.26136272727273
  lat: 42.274032363636366
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000343cac26bed05ec0a4ed4e2d1123454004a4a256bdd05ec0e702f2800d2345406676cc2fb9d05ec033dc80cf0f234540bb809719b6d05ec061aa99b51423454037ca5587b7d05ec0dc07c5fb16234540252eb6ffb7d05ec0e3546b61162345401e262bd0b8d05ec041fb47951723454036069d10bad05ec042d36de415234540066e9340b9d05ec0d2c19f8614234540acee4740bbd05ec056eeaaac12234540343cac26bed05ec0a4ed4e2d11234540
  bbox:
  - -123.2616059
  - 42.2738496
  - -123.2611145
  - 42.2741572
  index_anchor_offset_m: 5.31
---

# 15000239 — Lippincott, William J. and Sarah Wagner, House

14601 Watergap Rd., Williams, Josephine County, Oregon.

Status **finished**. GERS `9c6116c0-28ec-42c5-915a-106ef8d33805`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/15000239.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint 568m2 (~6114sqft) larger than 4600sqft house; likely deck/daylight-basement projection retained in footprint walls, Little House not evidenced as merged in photo/footprint

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**15000239 — Lippincott, William J. and Sarah Wagner, House, Williams**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/15000239-Text.pdf` with embedded photos (separate Photos PDF absent/stub); exterior photo pages viewed. Section 7 read; exterior photos viewed.

Evidence: Sec7+embedded photos: 1st Contemporary 1951 sprawling angled arc plan, stepped multiple roof levels clerestories, redwood + pinkish Arizona Stone ashlar, large south fixed glass to deck; photos low white/redwood wings stone chimney

Model: bespoke script `pipeline/manual/15000239.py`, rooted in Overture footprint 568 m2, GERS `9c6116c0-28ec-42c5-915a-106ef8d33805`, front outward azimuth 160 deg, eave 3.6 m, total 5.6 m, 1 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/9c6116c0-28ec-42c5-915a-106ef8d33805/` (metadata.json + model.gltf only, 134730 bytes, sha256 3f9d92d88e2ef43e…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/15000239-Text.pdf`), nomination Text PDF with embedded photos, exterior photo pages viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: central 10x8m accent box read as floating slab, not stepped clerestory; removed, added south deck, glass clerestory strip and stone chimney emphasis. Footprint larger than 4600sqft house noted as mismatch in metadata. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint 568m2 (~6114sqft) larger than 4600sqft house; likely deck/daylight-basement projection retained in footprint walls, Little House not evidenced as merged in photo/footprint.
Packet: `models/oregon/by-gers/9c6116c0-28ec-42c5-915a-106ef8d33805/` metadata.json + model.gltf only (137607 bytes, sha256 4f1e99d455a6…). No manifest/sculpt-progress updated, no publishing.
