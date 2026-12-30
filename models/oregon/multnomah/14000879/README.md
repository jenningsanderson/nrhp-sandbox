---
nrhp_ref: '14000879'
nrhp_refs_all:
- '14000879'
name: Heathman Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 723 SW. Salmon St.
gers_id: 36a7cf7f-1f31-450b-9022-6f8531127017
status: finished
publishable: true
held_reason: null
lon: -122.68133317142858
lat: 45.51777235714285
eave_height_m: 36.2
total_height_m: 36.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000879.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000879.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000879
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint stepped N edge = lightwell; matches U-plan description
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/14000879.py
model_file: models/oregon/multnomah/models-by-gers/36a7cf7f-1f31-450b-9022-6f8531127017.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68133317142858
  lat: 45.51777235714285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000038f2e5aa9eab5ec04367e3d242c246408e36339f98ab5ec0eb41f79b3fc246401efaee5696ab5ec0400d840948c246408e05854199ab5ec0d4c6229749c24640f83f76cd9aab5ec0c29db0694ac24640fd5536629cab5ec02df246414bc2464038f2e5aa9eab5ec04367e3d242c24640
  bbox:
  - -122.6815593
  - 45.5175662
  - -122.681051
  - 45.5179216
  index_anchor_offset_m: 3.83
---

# 14000879 — Heathman Hotel

723 SW. Salmon St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `36a7cf7f-1f31-450b-9022-6f8531127017`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14000879.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint stepped N edge = lightwell; matches U-plan description

## Gaps

- Capital header-bond panels as belt/cornice only; awnings not separate

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**14000879 Heathman Hotel (Portland) — manual review**

Sources: nomination Text + Photos cached sequentially in `conflation/oregon/cache/`, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/14000879.py`, footprint-rooted via `_oregon_builder.py` + `_oregon_helpers.py`. No generic generator, no photo textures.
Packet: `models/oregon/by-gers/36a7cf7f-1f31-450b-9022-6f8531127017/` (metadata.json + model.gltf, 4104 tris, 596393 bytes).
Status: **publishable**

View compared: S/W facades vs Photo 1 exterior.

### Iteration 1 -> 2
Render1 party-wall azimuth + fan roof; iter2 SW azimuth + slab roof, cream base/dark shaft/belts visible. Capital panels simplified.
Renders: render1, render2 (painter-sort artifacts on some roof/wall triangles are render-only; glTF double-sided).

### Evidence / gaps
- Text: 11-story tapestry brick, 9-bay S, paired W, cream terra-cotta 2-story base, belts above 3rd/9th, capital panels, cornice, central entries, N lightwell U-plan
- Photos viewed: dark red shaft over cream base, white belts, awnings, corner S/W view
- Gap: Capital header-bond panels as belt/cornice only; awnings not separate
- Footprint: Footprint stepped N edge = lightwell; matches U-plan description

### Independent review — iteration 3
Reviewer did not sculpt this model. Read cached nomination text in `conflation/oregon/cache/`, viewed photo pages (pdftoppm) and render2, fixed largest discrepancies in `pipeline/manual/14000879.py`, reran with argument `3`.
Status: **publishable**
Packet after iter3: `models/oregon/by-gers/36a7cf7f-1f31-450b-9022-6f8531127017/` (6662 tris, 965586 bytes, metadata iterations=3).
Fixes: Footprint flat roof replacing offset slab sticking NW; S 9 bays and W bays as paired windows; dark storefront awnings S/W; cream capital panels between floors 10/11 (Text PDF photos/figures; Photos PDF is not-digitized placeholder).
Remaining: Capital header-bond detail as panels only; N lightwell U-plan upper floors follow footprint step only.
Renders: render1, render2, render3 (painter-sort artifacts on some roof/wall triangles are render-only; glTF double-sided).
