---
nrhp_ref: '86002957'
nrhp_refs_all:
- '86002957'
name: Eagle's Store
state: montana
county: Gallatin
county_slug: gallatin
city: West Yellowstone
address: 3 Canyon St.
gers_id: 99009648-b2cc-4e5e-9a07-56acd1be669d
status: held
publishable: false
held_reason: Footprint clearly wrong vs nomination/photos (41m2 vs three-section store); sculpted at estimated
  scale, held pending rematch.
lon: null
lat: null
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002957.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002957.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002957
quality:
  verdict: held-unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Held status with held_reason recorded; no judge verdict or rubric scores recorded, sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: Footprint clearly wrong vs nomination/photos (41m2 vs three-section store); sculpted at
    estimated scale, held pending rematch.
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86002957.py
model_file: models/montana/gallatin/models-by-gers/99009648-b2cc-4e5e-9a07-56acd1be669d.gltf
index: models/montana/gallatin/index.yaml
---

# 86002957 — Eagle's Store

3 Canyon St., West Yellowstone, Gallatin County, Montana.

Status **held** — held: Footprint clearly wrong vs nomination/photos (41m2 vs three-section store); sculpted at estimated scale, held pending rematch.. GERS `99009648-b2cc-4e5e-9a07-56acd1be669d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002957.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002957 Eagle's Store — manual review**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially (2s pauses) into `conflation/batch2/cache/`, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/86002957.py`, footprint-rooted via `_batch2_builder.py`. No generic generator, no photo textures. Palette inferred from B&W photos + text materials (labeled in metadata).

View compared: three log sections + gas canopy vs W/NW/S photos.

### Iteration 1 -> 2
Render1 canopy detached/oversized; moved canopy closer and shrank, wings/dormers/balconies retained.
Renders: render1, render2 (painter-sort artifacts on some roof/opening planes are render-only; glTF is double-sided).

### Evidence
- Text: three log/shingle sections 1927/1928/1929-30, gable-end entries w/ plate glass+transoms, balconies under bracketed eaves, tripled dormers, steep central gable, 1961 gas canopy on log columns, 1965 mansard NW addition
- Photos W/NW/S: rustic log store, steep roofs, dormers, canopy island in front, signs

### Remaining gaps / flags
- HELD footprint mismatch; overall dims estimated from photos/text (no dims in nomination)
- Signage/bracket detail simplified; palette dark log/shingle from text+B&W
- Footprint: MAJOR: footprint 41m2 4.8x8.5m vs three-section store ~30m across in photos; model at estimated true scale at centroid, needs rematch

HELD: Footprint clearly wrong vs nomination/photos (41m2 vs three-section store); sculpted at estimated scale, held pending rematch.

### Independent review (render3, 2026-12-27) — HELD
Reviewer did not sculpt. Re-read cached nomination text, viewed nomination photos vs render2, fixed largest discrepancies, reran script arg 3 and viewed render3 (render3). Camera to SW; gas canopy moved from detached slab to directly in front of central section on 4 log columns (text/photos) with fascia; 1965 mansard addition shrunk; large tripled dormers widened/gabled; balcony doors narrowed. Footprint challenge stands: 41m2 vs three-section store ~30m across - HELD pending rematch.
