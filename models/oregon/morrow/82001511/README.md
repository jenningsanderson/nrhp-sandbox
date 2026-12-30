---
nrhp_ref: '82001511'
nrhp_refs_all:
- '82001511'
name: Heppner Hotel
state: oregon
county: Morrow
county_slug: morrow
city: Heppner
address: 124 N. Main St.
gers_id: 72dc4a2e-0147-44ee-a9e4-cc741b625bcd
status: held
publishable: false
held_reason: Footprint oversize/merged (1913m2 vs 726m2 text dimensions); rematch to true 62x126ft building
  before publish
lon: null
lat: null
eave_height_m: 10.6
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001511.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001511.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001511
quality:
  verdict: held
  held_reason: Footprint oversize/merged (1913m2 vs 726m2 text dimensions); rematch to true 62x126ft building
    before publish
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/82001511.py
model_file: models/oregon/morrow/models-by-gers/72dc4a2e-0147-44ee-a9e4-cc741b625bcd.gltf
index: models/oregon/morrow/index.yaml
---

# 82001511 — Heppner Hotel

124 N. Main St., Heppner, Morrow County, Oregon.

Status **held** — held: Footprint oversize/merged (1913m2 vs 726m2 text dimensions); rematch to true 62x126ft building before publish. GERS `72dc4a2e-0147-44ee-a9e4-cc741b625bcd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82001511.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82001511 Heppner Hotel (Heppner) — manual review**

Sources: nomination Text + Photos cached sequentially in `conflation/oregon/cache/`, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/82001511.py`, footprint-rooted via `_oregon_builder.py` + `_oregon_helpers.py`. No generic generator, no photo textures.
Packet: `models/oregon/by-gers/72dc4a2e-0147-44ee-a9e4-cc741b625bcd/` (metadata.json + model.gltf, 1064 tris, 158433 bytes).
Status: **HELD** — Footprint oversize/merged (1913m2 vs 726m2 text dimensions); rematch to true 62x126ft building before publish

View compared: N/W elevations vs north photo.

### Iteration 1 -> 2
Render1 solid eave/entablature boxes filled roof; iter2 face bands only. HELD footprint oversize.
Renders: render1, render2 (painter-sort artifacts on some roof/wall triangles are render-only; glTF double-sided).

### Evidence / gaps
- Text: 3-story Mediterranean stucco, 62x126ft, W 3-bay entrance+marquee, N 8 bays, entablature, tile eave, panelled parapet
- Photo viewed: N elevation cream stucco, ground bays, tile eave band, parapet
- Gap: U-shaped upper lightwell not cut; S/E clay-tile unfinished walls same stucco color
- Footprint: HELD: footprint 1913m2 42x47m vs text 62x126ft=726m2; merged/oversize polygon, model at true size on NW frontages

### Independent review — iteration 3
Reviewer did not sculpt this model. Read cached nomination text in `conflation/oregon/cache/`, viewed photo pages (pdftoppm) and render2, fixed largest discrepancies in `pipeline/manual/82001511.py`, reran with argument `3`.
Status: **HELD** — held flag/reason retained in metadata.json (top-level, provenance, model)
Packet after iter3: `models/oregon/by-gers/72dc4a2e-0147-44ee-a9e4-cc741b625bcd/` (1208 tris, 179210 bytes, metadata iterations=3).
Fixes: Roof raised to parapet (was deep dark trench); tile eave slimmed; centre W entrance door narrowed from full-bay brown slab; fire escapes N+W and N ground awnings (photos 7,11,12). HELD stays.
Remaining: HELD stays: footprint 1913m2 merged/oversize vs text 62x126ft=726m2; rematch to true building before publish. U-shaped upper lightwell not cut.
Renders: render1, render2, render3 (painter-sort artifacts on some roof/wall triangles are render-only; glTF double-sided).
