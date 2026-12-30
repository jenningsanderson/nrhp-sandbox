---
nrhp_ref: '86002779'
nrhp_refs_all:
- '86002779'
name: Griffen House
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 205 Gallatin St.
gers_id: 10629857-fd0f-43f9-b9a1-30c610919a35
status: held
publishable: false
held_reason: Footprint clearly wrong vs nomination (259m2 merged diagonal vs 28x40ft house); sculpted
  at true scale, held pending rematch.
lon: null
lat: null
eave_height_m: 4.1
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002779.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002779.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002779
quality:
  verdict: held
  held_reason: Footprint clearly wrong vs nomination (259m2 merged diagonal vs 28x40ft house); sculpted
    at true scale, held pending rematch.
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86002779.py
model_file: models/montana/sanders/models-by-gers/10629857-fd0f-43f9-b9a1-30c610919a35.gltf
index: models/montana/sanders/index.yaml
---

# 86002779 — Griffen House

205 Gallatin St., Thompson Falls, Sanders County, Montana.

Status **held** — held: Footprint clearly wrong vs nomination (259m2 merged diagonal vs 28x40ft house); sculpted at true scale, held pending rematch.. GERS `10629857-fd0f-43f9-b9a1-30c610919a35`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002779.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002779 Griffen House — manual review**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially (2s pauses) into `conflation/batch2/cache/`, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/86002779.py`, footprint-rooted via `_batch2_builder.py`. No generic generator, no photo textures. Palette inferred from B&W photos + text materials (labeled in metadata).

View compared: SE/south porch + east stone chimney vs photo looking NW.

### Iteration 1 -> 2
Render1 duplicate north door in roof plane, oversized chimney, floating porch slab; removed duplicate panels, slimmed chimney, added porch posts.
Renders: render1, render2 (painter-sort artifacts on some roof/opening planes are render-only; glTF is double-sided).

### Evidence
- Text: 28x40ft 1.5-story bungalow, half siding/half wood shingles, gable composite roof, twin south dormers, covered south porch, picture windows, north carport, exposed rafter ends/brackets
- Photo looking NW: stone chimney on east gable, shingled upper gable, south porch left, carport right

### Remaining gaps / flags
- HELD footprint mismatch (below); palette inferred from B&W photo
- Rafter tails/brackets simplified; west stair omitted
- Footprint: MAJOR: footprint 259m2, 24.8x22m diagonal merged polygon vs documented 28x40ft (104m2) house; model at true scale at centroid, needs rematch

HELD: Footprint clearly wrong vs nomination (259m2 merged diagonal vs 28x40ft house); sculpted at true scale, held pending rematch.

### Independent review (render3, 2026-12-27) — HELD
Reviewer did not sculpt. Re-read cached nomination text, viewed nomination photos vs render2, fixed largest discrepancies, reran script arg 3 and viewed render3 (render3). Render2 was a rear/north view hiding the south porch and twin dormers. Re-aimed to SE camera (photo looking NW), gabled/widened dormers, porch posts/railing/steps, east windows corrected to 2 per story per text, chimney cap. Footprint challenge stands: 259m2 merged diagonal vs documented 28x40ft house - HELD pending rematch, model at true scale at centroid.
