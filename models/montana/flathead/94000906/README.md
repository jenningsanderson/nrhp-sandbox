---
nrhp_ref: '94000906'
nrhp_refs_all:
- '94000906'
name: O'Neil Lumber Company Office
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 424 Main St.
gers_id: 0287a486-937a-4422-a96f-a59a178b7785
status: finished
publishable: true
held_reason: null
lon: -114.31254942000001
lat: 48.1944425
eave_height_m: 6.9
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000906.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000906.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000906
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Independent review recorded in judge_summary but no verdict or rubric scores; sculpting package verdict UNJUDGED (no JUDGE.md). Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/94000906.py
model_file: models/montana/flathead/models-by-gers/0287a486-937a-4422-a96f-a59a178b7785.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31254942000001
  lat: 48.1944425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000777bb548ff935cc032fa1bfee41848401cdc8c8903945cc0b5b05d90e31848403494241903945cc081199d3de11848408f334dd8fe935cc0fd625babe2184840777bb548ff935cc032fa1bfee4184840
  bbox:
  - -114.3127159
  - 48.1943738
  - -114.3124295
  - 48.1944883
  index_anchor_offset_m: 26.12
---

# 94000906 — O'Neil Lumber Company Office

424 Main St., Kalispell, Flathead County, Montana.

Status **finished**. GERS `0287a486-937a-4422-a96f-a59a178b7785`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000906.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Painted wall sign not reproduced (no textures)
- Rear wing gable sits over rear third per text; exact junction inferred

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**94000906 O'Neil Lumber Company Office — manual review (Tier B tranche 3/5)**

Sources: nomination Text + Photos PDFs cache-first in `conflation/batch2/cache/` (sequential fetch, 2s pauses), text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/94000906.py`, footprint-rooted via `_batch2_builder.py` helpers copied/adapted from `90001204.py`. No generic generator, no photo textures.
Packet: `models/montana/by-gers/0287a486-937a-4422-a96f-a59a178b7785/` (metadata.json + model.gltf). No manifest edit.

View compared: E brick front, arched upper pair, rear gabled wing vs SE/S photos.

### Iteration 1 -> 2
Render1 flat-roof fan artifact; flat slab + corbelled cornice band.
Renders: render1, render2 (viewed vs photos; painter-sort fan artifacts on flat roofs are render-only, glTF is double-sided).

### Remaining gaps / flags
Painted sign omitted; rear-wing junction inferred.

### Iteration 3 — Independent review (tranche 3, reviewer did not sculpt)
Re-read cache Text PDF, viewed cache Photos PDF pages and render2, checked REVIEW/script/metadata. Largest discrepancy fixed: S elevation had 9 invented rectangular windows vs photo/text 3 arched (one door) + upper door; corrected S fenestration, shifted/narrowed rear gable north with brick build-up on S per text, render azimuth flipped to S/front photo view.
Rerun with arg 3; render3 (render3) viewed against photos. Metadata updated: iterations=3, independentReview recorded, renders include render3. Held: no.
