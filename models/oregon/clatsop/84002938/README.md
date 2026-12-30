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
lon: -123.8299081
lat: 46.1886289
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
