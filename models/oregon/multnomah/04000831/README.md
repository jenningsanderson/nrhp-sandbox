---
nrhp_ref: 04000831
nrhp_refs_all:
- 04000831
name: Hotel Alder
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 415 SW Alder St.
gers_id: 048e15ad-c245-407c-a19a-815d55072b83
status: finished
publishable: true
held_reason: null
lon: -122.67640544000001
lat: 45.51945192
eave_height_m: 16.9
total_height_m: 17.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000831.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000831.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000831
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
source_script: pipeline/manual/04000831.py
model_file: models/oregon/multnomah/models-by-gers/048e15ad-c245-407c-a19a-815d55072b83.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67640544000001
  lat: 45.51945192
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000a52e19c748ab5ec00ac446b478c2464006572f7546ab5ec070fac44b81c24640df7f75664cab5ec02728ea7184c246407e575fb84eab5ec0c1f16bda7bc24640a52e19c748ab5ec00ac446b478c24640
  bbox:
  - -122.6766797
  - 45.5193086
  - -122.6761754
  - 45.5196669
  index_anchor_offset_m: 4.31
---

# 04000831 — Hotel Alder

415 SW Alder St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `048e15ad-c245-407c-a19a-815d55072b83`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/04000831.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Window grouping as wide panels; lightwells U-plan upper floors not cut

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**04000831 Hotel Alder (Portland) — manual review**

Sources: nomination Text + Photos cached sequentially in `conflation/oregon/cache/`, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/04000831.py`, footprint-rooted via `_oregon_builder.py` + `_oregon_helpers.py`. No generic generator, no photo textures.
Packet: `models/oregon/by-gers/048e15ad-c245-407c-a19a-815d55072b83/` (metadata.json + model.gltf, 1260 tris, 185982 bytes).
Status: **publishable**

View compared: S/E corner vs corner photos.

### Iteration 1 -> 2
Render1 fan roof; iter2 slab roof + corner azimuth. Grouped-window panels, dark base, cornice retained; lightwells not cut.
Renders: render1, render2 (painter-sort artifacts on some roof/wall triangles are render-only; glTF double-sided).

### Evidence / gaps
- Text: 4-story+mezzanine quarter-block, S/E 5-bay pilaster facades grouped windows, spandrel medallions, dentil cornice, tall storefront pedestal
- Photos viewed: dark base, grey upper floors, grouped windows, projecting cornice at SE corner
- Gap: Window grouping as wide panels; lightwells U-plan upper floors not cut
- Footprint: None

### Independent review — iteration 3
Reviewer did not sculpt this model. Read cached nomination text in `conflation/oregon/cache/`, viewed photo pages (pdftoppm) and render2, fixed largest discrepancies in `pipeline/manual/04000831.py`, reran with argument `3`.
Status: **publishable**
Packet after iter3: `models/oregon/by-gers/048e15ad-c245-407c-a19a-815d55072b83/` (2880 tris, 420100 bytes, metadata iterations=3).
Fixes: Footprint flat roof replacing inset slab trench; 5 bays x 3 grouped windows S/E instead of single dark panel per bay; pilaster strips and spandrel bands S/E; fire-escape platforms E (photos 1-3).
Remaining: Window grouping as panels with pilasters, medallions not modeled; lightwells U-plan upper floors not cut.
Renders: render1, render2, render3 (painter-sort artifacts on some roof/wall triangles are render-only; glTF double-sided).
