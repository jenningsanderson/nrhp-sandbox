---
nrhp_ref: '87001280'
nrhp_refs_all:
- '87001280'
name: Stevens, Dominic, House
state: montana
county: Big Horn
county_slug: big_horn
city: Lodge Grass
address: 10 W. Hester Ave.
gers_id: 7e84ab0e-ec31-4d5d-ba66-22dafa413891
status: finished
publishable: true
held_reason: null
lon: -107.36816646
lat: 45.313766720000004
eave_height_m: 3.5
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001280.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001280.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001280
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
source_script: pipeline/manual/87001280.py
model_file: models/montana/big_horn/models-by-gers/7e84ab0e-ec31-4d5d-ba66-22dafa413891.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.36816646
  lat: 45.313766720000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t4/phase1.json
  footprint_wkb_hex: 010300000001000000050000006fe0c4468fd75ac061ea9dc02aa84640f7d4a01e91d75ac0c020e9d32aa84640ce6cfc2e91d75ac00ff8b2a327a84640467820578fd75ac045813e9127a846406fe0c4468fd75ac061ea9dc02aa84640
  bbox:
  - -107.3682363
  - 45.3137075
  - -107.3681199
  - 45.313807
  index_anchor_offset_m: 13.63
---

# 87001280 — Stevens, Dominic, House

10 W. Hester Ave., Lodge Grass, Big Horn County, Montana.

Status **finished**. GERS `7e84ab0e-ec31-4d5d-ba66-22dafa413891`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001280.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Jerkinhead approximated as hipped gable; porch hip as slab
- Block rustication via coursing bands

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001280 Stevens, Dominic, House — manual review (Tier B tranche 3/5)**

Sources: nomination Text + Photos PDFs cache-first in `conflation/batch2/cache/` (sequential fetch, 2s pauses), text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/87001280.py`, footprint-rooted via `_batch2_builder.py` helpers copied/adapted from `90001204.py`. No generic generator, no photo textures.
Packet: `models/montana/by-gers/7e84ab0e-ec31-4d5d-ba66-22dafa413891/` (metadata.json + model.gltf). No manifest edit.

View compared: N porch + cedar gable vs 1986 photos.

### Iteration 1 -> 2
Render1 porch/cedar panel on wrong local axis (panel on roof slope); corrected to north gable (local +x), 4 porch columns aligned.
Renders: render1, render2 (viewed vs photos; painter-sort fan artifacts on flat roofs are render-only, glTF is double-sided).

### Remaining gaps / flags
Jerkinhead as hipped gable; block coursing bands.

### Iteration 3 — Independent review (tranche 3, reviewer did not sculpt)
Re-read cache Text PDF, viewed cache Photos PDF pages and render2, checked REVIEW/script/metadata. Largest discrepancy fixed: Vertical cedar N gable was protruding box tower; replaced with flush clipped trapezoid cedar panel under jerkinhead and added porch balustrade per 1986 photos.
Rerun with arg 3; render3 (render3) viewed against photos. Metadata updated: iterations=3, independentReview recorded, renders include render3. Held: no.
