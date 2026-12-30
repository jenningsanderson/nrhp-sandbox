---
nrhp_ref: '84002938'
nrhp_refs_all:
- '84002938'
name: Astor Building
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 1203 Commercial St.
gers_id: 7b8aae45-5c06-46e5-88d7-37ecaa5abb4c
status: finished
publishable: true
held_reason: null
lon: -123.83002534545454
lat: 46.18862157727273
eave_height_m: 9.05
total_height_m: 14.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002938.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002938.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002938
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: publishable. | Verdict: publishable, held=false preserved
    (no demotion). independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84002938.py
model_file: models/oregon/clatsop/models-by-gers/7b8aae45-5c06-46e5-88d7-37ecaa5abb4c.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.83002534545454
  lat: 46.18862157727273
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000160000002eb594e219f55ec0f541e0922d184740cddfcecf1ef55ec024f48eae2d1847401a6371491ff55ec0e81d5d5b2e184740250bf37920f55ec0c5a9d6c22c18474055617d4d20f55ec07e8747872c1847403115d16520f55ec082bf0413241847405bc2908b20f55ec0114cdaf9231847407e5358a920f55ec0be1f6dd223184740a8e90ebd20f55ec04779419f23184740194630c420f55ec0be95366623184740070951be20f55ec035b22b2d231847403d92dcab20f55ec02a4c29f922184740aec0eb8e20f55ec0ada00ed02218474019d3026a20f55ec012ae36b522184740de2d7f7420f55ec0de78d21d1f184740192f27b220f55ec07338a91e1f184740600c9bb720f55ec092297a3b1d184740f011d66b1ff55ec0566ded331d1847405b52ff6a1ff55ec0bb044c851d18474070bb2b161af55ec0cd1319671d184740b78196091af55ec08115f1e7251847402eb594e219f55ec0f541e0922d184740
  bbox:
  - -123.8301249
  - 46.1883912
  - -123.8297049
  - 46.1889147
  index_anchor_offset_m: 9.07
---

# 84002938 — Astor Building

1203 Commercial St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `7b8aae45-5c06-46e5-88d7-37ecaa5abb4c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002938.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Main roof form behind parapet inferred low hip from side photo (text only: red tile replaced by shingles); bay counts from footprint length/photo rhythm; stucco/tile colours inferred (B&W)

## Judge / review summary

Review verdicts: Verdict: publishable. | Verdict: publishable, held=false preserved (no demotion). independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84002938 Astor Building (Liberty Theater), Astoria — manual review**

Sources: nomination Text+Photos cache read/viewed. Footprint incl. NW diagonal tower + rounded SW corner matches text — publishable.
Model: 2-story stucco Italian Renaissance, Tuscan colonnade+balcony on N/W/S, storefronts+transoms, 2nd band windows, frieze/cornice, NE/SW corner towers hip tile roofs, NW theater tower at 45deg w/ Palladian window, niches, pilasters, marquee, foyer arch.
Render1: main hip roof huge/red, wrong viewpoint. Fix: AZ230, main roof low inset shingle hip, tile material only on towers.
Render2 vs photo: colonnade/tower/marquee read; main roof now subordinate. Gaps: main roof form inferred, bay counts from footprint/photo, colours B&W-inferred.
Verdict: publishable.

### Independent review (iteration 3)
Reviewer did not sculpt original. Re-read cached nomination Text, viewed cached Photos (first 3 photo pages), render2, script and metadata.
Largest discrepancy: SW corner tower placed on mid-west rounded bump instead of true SW corner; main hip roof too dominant/red tower roofs vs dark photo roofs.
Fix: Moved SW tower+arched door/window to (-3.9,-21.0) SW corner, shrank/lowered inset main hip (9.08-9.38m), darkened tile/shingle colour. Reran script with render3 and viewed render3.
Render3: NW Liberty tower/marquee, colonnade/balcony, NE+SW hip towers at corners read. Remaining: main roof form/bay counts inferred, colours B&W.
Verdict: publishable, held=false preserved (no demotion).
