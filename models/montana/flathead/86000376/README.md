---
nrhp_ref: '86000376'
nrhp_refs_all:
- '86000376'
name: Upper Logging Lake Snowshoe Cabin
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Near head of Logging Lake
gers_id: 976c4efb-8db9-4211-bae3-a6f146bb83d6
status: finished
publishable: true
held_reason: null
lon: -114.023633212
lat: 48.776713819000065
eave_height_m: 2.55
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000376.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000376.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000376
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Independent review recorded in judge_summary but no verdict or rubric scores; sculpting package verdict UNJUDGED (no JUDGE.md). Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86000376.py
model_file: models/montana/flathead/models-by-gers/976c4efb-8db9-4211-bae3-a6f146bb83d6.gltf
index: models/montana/flathead/index.yaml
---

# 86000376 — Upper Logging Lake Snowshoe Cabin

Near head of Logging Lake, West Glacier, Flathead County, Montana.

Status **finished**. GERS `976c4efb-8db9-4211-bae3-a6f146bb83d6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000376.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86000376 Upper Logging Lake Snowshoe Cabin — manual review**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/86000376.py`, footprint-rooted via `_batch2_builder.py`. No generic generator.

View compared: Porch + chimney vs Photo 1.

### Iteration 1 -> 2
Same porch-roof visibility fix as Lower Nyack (underside+fascia, az285). Log stripes, rock foundation, three 4-light windows, cinderblock ridge chimney read as photo.

Renders: render1, render2 (painter-sort artifacts on some openings are render-only; glTF is double-sided).

### Remaining gaps / flags
Plan dims from standard snowshoe type; footprint width over.

### Independent review 2026-12-24 — FIXED
Independent review read Text+addendum cache, viewed Photo 1 + interiors + render2. Fixed render3 (az55 front porch): planar low-pitch gable, panel openings (3 four-light windows total), smaller coursed cinderblock chimney. Remaining: plan dims from standard snowshoe type, footprint width over, door position inferred.
Render: render3 viewed and iterated (azimuth/painter-sort checks; glTF double-sided).
