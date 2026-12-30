---
nrhp_ref: '100007456'
nrhp_refs_all:
- '100007456'
name: Golden West Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 707 NW Everett St.
gers_id: 342eefd0-a196-4d84-be88-8a7e8c8be291
status: finished
publishable: true
held_reason: null
lon: -122.67790112
lat: 45.52534438
eave_height_m: 14.0
total_height_m: 18.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007456.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007456.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007456
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100007456.py
model_file: models/oregon/multnomah/models-by-gers/342eefd0-a196-4d84-be88-8a7e8c8be291.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67790112
  lat: 45.52534438
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000af8e2d1565ab5ec0b570b43e40c346404337fb0365ab5ec0413855ad3bc34640765dae345fab5ec0e7621dd83bc34640e1b4e0455fab5ec05c9b7c6940c34640af8e2d1565ab5ec0b570b43e40c34640
  bbox:
  - -122.6780446
  - 45.5252587
  - -122.6776859
  - 45.5254032
  index_anchor_offset_m: 3.17
---

# 100007456 — Golden West Hotel

707 NW Everett St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `342eefd0-a196-4d84-be88-8a7e8c8be291`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100007456.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Fire escape simplified to awning/sign elements; skylight as low box

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100007456 Golden West Hotel (Portland) — manual review**

Sources: nomination Text + Photos cached sequentially in `conflation/oregon/cache/`, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/100007456.py`, footprint-rooted via `_oregon_builder.py` + `_oregon_helpers.py`. No generic generator, no photo textures.
Packet: `models/oregon/by-gers/342eefd0-a196-4d84-be88-8a7e8c8be291/` (metadata.json + model.gltf, 2964 tris, 431418 bytes).
Status: **publishable**

View compared: S/E facades vs nomination Photos 1-3.

### Iteration 1 -> 2
NPS Text/Photos are placeholder PNGs; Portland nomination PDF cached/read, photos viewed. Render1 SE view already matched white brick/teal mansard/dormers; iter2 unchanged geometry, verified. Fire escape simplified.
Renders: render1, render2 (painter-sort artifacts on some roof/wall triangles are render-only; glTF double-sided).

### Evidence / gaps
- Portland nomination (NPS PDFs are placeholders): 5-story, brick floors1-4, corbel courses/cornice, metal mansard 5th w/ pedimented dormers, 7-bay S, segmental-arch windows, storefronts, inset SE entry, blade sign
- Photos viewed: white-painted brick, teal mansard+dormers, fire escape E, storefront base
- Gap: Fire escape simplified to awning/sign elements; skylight as low box
- Footprint: None

### Independent review — iteration 3
Reviewer did not sculpt this model. Read cached nomination text in `conflation/oregon/cache/`, viewed photo pages (pdftoppm) and render2, fixed largest discrepancies in `pipeline/manual/100007456.py`, reran with argument `3`.
Status: **publishable**
Packet after iter3: `models/oregon/by-gers/342eefd0-a196-4d84-be88-8a7e8c8be291/` (3144 tris, 457329 bytes, metadata iterations=3).
Fixes: Awnings across S+E storefronts (was one slab repeated 3x); fire-escape platforms/rails S+E (Portland nomination photos 1-3); blade sign shrunk so it no longer obscures SE corner; skylight low roof-colour instead of white block on mansard.
Remaining: Fire escape is platform/rail massing, no stair flights; dormer pediments simplified.
Renders: render1, render2, render3 (painter-sort artifacts on some roof/wall triangles are render-only; glTF double-sided).
