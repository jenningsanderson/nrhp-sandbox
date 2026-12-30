---
nrhp_ref: '86002780'
nrhp_refs_all:
- '86002780'
name: Hoyt House
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 204 Gallatin St.
gers_id: 39ef2e39-f054-4810-ab1a-738b1e4e2c84
status: finished
publishable: true
held_reason: null
lon: -115.35066226
lat: 47.59776792
eave_height_m: 3.85
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002780.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002780.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002780
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: 'Footprint 13.5x17.2m/170m2 likely includes porch; indep review: porch columns/rail
    at polygon west edge under hip, front openings inset 1.9m behind them, no projection beyond polygon.
    Overture h5.74 vs hip ridge 6.9.'
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002780.py
model_file: models/montana/sanders/models-by-gers/39ef2e39-f054-4810-ab1a-738b1e4e2c84.gltf
index: models/montana/sanders/index.yaml
anchor:
  lon: -115.35066226
  lat: 47.59776792
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000037a38bf271d65cc0d3c732b385cc47409c960e8c72d65cc09a4b602981cc4740b5e1b03470d65cc09a93179980cc4740858ec29a6fd65cc0d40fea2285cc474037a38bf271d65cc0d3c732b385cc4740
  bbox:
  - -115.3507414
  - 47.5976745
  - -115.3505618
  - 47.5978302
  index_anchor_offset_m: 13.27
---

# 86002780 — Hoyt House

204 Gallatin St., Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `39ef2e39-f054-4810-ab1a-738b1e4e2c84`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002780.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 13.5x17.2m/170m2 likely includes porch; indep review: porch columns/rail at polygon west edge under hip, front openings inset 1.9m behind them, no projection beyond polygon. Overture h5.74 vs hip ridge 6.9.

## Gaps

- Garage NW excluded
- Leaded/diamond glass + lattice simplified (solid porch rail + posts)
- Dormer caps are slabs, not true hip dormer roofs

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002780 Hoyt House — manual review**

Sources read/viewed: Text + Photo p1 looking NE. Nomination text canonical; accepted Overture footprint roots plan/size (see metadata footprintMismatch).

Renders: render1 (iteration 1), render2 (iteration 2, final). Compared render vs nomination photo(s); largest discrepancies fixed:

- Iter1 dormers tiny slabs -> iter2 enlarged west+south hip dormers, full-width west porch, south bay, north 6 windows.

Remaining gaps/inference: Leaded glass/lattice simplified; dormer caps slab-like.

Script: pipeline/manual/86002780.py (bespoke; shared _batch2_builder primitives + _finish_st packet writer). No generic generator, no photo textures.

### Independent review (2026-12-24, not sculptor) — fixed

Read nomination text cache + viewed photo pages (pdftoppm; 100002299 substitute Text pp25-26) vs render2, script, metadata. Render3: render3 (viewed vs photo).

Fixed largest discrepancies: Porch projected beyond porch-inclusive polygon - removed projecting slab, four columns + solid rail at west polygon edge under hip, front door/picture window inset 1.9m behind columns; south bay yaw sign corrected + glass. Bowtie openings fixed.

Remaining gaps: Leaded/diamond glass + lattice simplified; dormer caps slab-like; west front not visible in az35 render3 (back-side view) - verify in 3D.
