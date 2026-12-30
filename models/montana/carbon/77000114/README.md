---
nrhp_ref: '77000114'
nrhp_refs_all:
- '77000114'
name: Ewing-Snell Ranch
state: montana
county: Carbon
county_slug: carbon
city: Dryhead
address: S of Dryhead
gers_id: bad26195-d872-4182-b69d-5f73a71fbfeb
status: finished
publishable: true
held_reason: null
lon: -108.2642283
lat: 45.08401362857143
eave_height_m: null
total_height_m: 3.265615701675415
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000114.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000114.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000114
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Independent review recorded in judge_summary but no verdict or rubric scores; sculpting package verdict UNJUDGED (no JUDGE.md). Status field is separate.'
  held_reason: null
  iterations: 4
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: Footprint 10.1x9.9m L-ish polygon followed; house L-plan reads weakly in ML polygon,
    flagged.
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/77000114.py
model_file: models/montana/carbon/models-by-gers/bad26195-d872-4182-b69d-5f73a71fbfeb.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.2642283
  lat: 45.08401362857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000070000005f6facd5e8105bc0b58185ddc18a464059f15712ea105bc0315bb22ac28a46406a8a5b60ea105bc068d608b3bf8a4640cb3ca87ae8105bc0da91ea3bbf8a464054967c47e8105bc038c2fddbc08a4640fa6184f0e8105bc0b56d1805c18a46405f6facd5e8105bc0b58185ddc18a4640
  bbox:
  - -108.2643052
  - 45.083961
  - -108.2641772
  - 45.0840505
  index_anchor_offset_m: 14.84
---

# 77000114 — Ewing-Snell Ranch

S of Dryhead, Dryhead, Carbon County, Montana.

Status **finished**. GERS `bad26195-d872-4182-b69d-5f73a71fbfeb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77000114.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 10.1x9.9m L-ish polygon followed; house L-plan reads weakly in ML polygon, flagged.

## Gaps

- Complex of 2+ contributing buildings: only matched ranch house modelled, shop/chicken house/sheds excluded
- Hip+front-gable junction simplified; porch roof is slab, posts plain
- Log chinking texture not modelled; colours inferred (B&W photos)

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**77000114 Ewing-Snell Ranch house, Dryhead — manual review**

Photo viewpoint compared: Front looking west / rear looking east. Nomination Text+Photos PDFs read/viewed 2026-12-24 (cache conflation/batch2/cache/77000114-Text.pdf, 77000114-Photos.pdf).

Iterations: Render1: white front gable oversized, chimney wall-coloured. Render2: gable lowered, brick chimney. Render3: stone chimney cap.

Note: shared render() is a painter's-algorithm preview; diagonal wall triangles can cover openings in the PNG that are correctly placed in the glTF (depth-buffered viewers render them fine).

Remaining gaps: Complex: only matched house modelled; L-plan weak in ML polygon; hip/front-gable junction simplified.

### Independent review (render3) — FIXED, pass with gaps
Re-read Section 7 (one-story L-plan log, hip roof, front gable, shed porch, massive rear brick chimney), viewed front/rear photos vs render2. Largest: chimney oversized and misplaced, hip too steep, bowtie windows. Fixed: chimney slimmed/lowered/moved to rear wall, ridge 5.2→4.85m; openings quad fix. Render3 viewed: white front gable, porch with two entrances, log walls, chimney behind ridge. Remaining: complex — only matched house modelled; L-plan weak in ML polygon; hip/front-gable junction simplified.
