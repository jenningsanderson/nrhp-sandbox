---
nrhp_ref: '85000646'
nrhp_refs_all:
- '85000646'
name: Valier Public School
state: montana
county: Pondera
county_slug: pondera
city: Valier
address: 820 3rd St.
gers_id: 4081ff50-b426-4b66-8757-dbd49d3d54e5
status: finished
publishable: true
held_reason: null
lon: -112.25666192222224
lat: 48.304584955555555
eave_height_m: 9.0
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000646.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000646.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000646
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint main+tower bump matches text; boiler addition extends west beyond polygon
    as documented
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/85000646.py
model_file: models/montana/pondera/models-by-gers/4081ff50-b426-4b66-8757-dbd49d3d54e5.gltf
index: models/montana/pondera/index.yaml
anchor:
  lon: -112.25666192222224
  lat: 48.304584955555555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000b735d88a6c105cc077c0d07eff264840805bc1806f105cc03c32569bff264840560a26a36f105cc06368d02bf9264840dac69fa86c105cc033b62110f926484081ac4c9d6c105cc0df69d729fb264840bdc799266c105cc0f7aba525fb264840994ddb1a6c105cc0f058c74cfd26484010502b966c105cc0d816f950fd264840b735d88a6c105cc077c0d07eff264840
  bbox:
  - -112.2568138
  - 48.3044758
  - -112.2565982
  - 48.3046755
  index_anchor_offset_m: 18.69
---

# 85000646 — Valier Public School

820 3rd St., Valier, Pondera County, Montana.

Status **finished**. GERS `4081ff50-b426-4b66-8757-dbd49d3d54e5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000646.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint main+tower bump matches text; boiler addition extends west beyond polygon as documented

## Gaps

- Stone coursing/carved lettering simplified; palette sandstone from text/B&W

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85000646 Valier Public School — manual review**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially (2s pauses) into `conflation/batch2/cache/`, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/85000646.py`, footprint-rooted via `_batch2_builder.py`. No generic generator, no photo textures. Palette inferred from B&W photos + text materials (labeled in metadata).

View compared: east tower front + hip roof vs photos all elevations.

### Iteration 1 -> 2
Render1 tower cap read flat; raised main hip ridge and tower cap with trim course, chute/addition retained.
Renders: render1, render2 (painter-sort artifacts on some roof/opening planes are render-only; glTF is double-sided).

### Evidence
- Text: 2-story+basement sandstone, 3-bay symmetric, projecting central bell tower, hipped cedar roof, stucco tower w/ metal detail+hipped cap, arched stair window, 3/1 sash, rear boiler addition, fire-escape chute
- Photos all elevations: stone massing, tower front, hip roof, rear chute, side windows

### Remaining gaps / flags
- Stone coursing/carved lettering simplified; palette sandstone from text/B&W
- Footprint: Footprint main+tower bump matches text; boiler addition extends west beyond polygon as documented

### Independent review (render3, 2026-12-27) — publishable
Reviewer did not sculpt. Re-read cached nomination text, viewed nomination photos vs render2, fixed largest discrepancies, reran script arg 3 and viewed render3 (render3). Bell tower narrowed/projected with open belfry (dark openings, corner posts) and wide gently-hipped cap replacing flat trim band; main hip ridge lowered below cap per photos; daylight-basement windows added all sides. Footprint main+tower bump matches text; publishable.
