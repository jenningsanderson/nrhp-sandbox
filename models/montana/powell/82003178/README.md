---
nrhp_ref: '82003178'
nrhp_refs_all:
- '82003178'
name: Trask Hall
state: montana
county: Powell
county_slug: powell
city: Deer Lodge
address: 703 5th Ave.
gers_id: 945bd021-f6f6-4340-82a7-98951cbbb04c
status: held
publishable: false
held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held
  from manifest/map pending rematch (see gaps/independentReview).'
lon: null
lat: null
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003178.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003178.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003178
quality:
  verdict: held
  held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but
    held from manifest/map pending rematch (see gaps/independentReview).'
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: 'True'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/82003178.py
model_file: models/montana/powell/models-by-gers/945bd021-f6f6-4340-82a7-98951cbbb04c.gltf
index: models/montana/powell/index.yaml
---

# 82003178 — Trask Hall

703 5th Ave., Deer Lodge, Powell County, Montana.

Status **held** — held: Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held from manifest/map pending rematch (see gaps/independentReview).. GERS `945bd021-f6f6-4340-82a7-98951cbbb04c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003178.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

True

## Gaps

- FOOTPRINT MISMATCH: polygon 524m2 / 28.3x21.6m vs nomination central block 55'6"x24'8" + south wing 35'6"x28'8" (~220m2)
- bay counts scaled to oversized footprint, not nomination 6x3 / 3x3
- corbelling simplified to trim band

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003178 manual model review**

Photos #1 west/#2 south-east vs render az100: brick 2st on granite basement, hipped shingle roof (steepened iter2), louvered cupola+finial at west ridge (62ft nomination), tall regular windows. GAP: FOOTPRINT MISMATCH 524m2 vs ~220m2 nomination blocks; bays scaled to footprint.

Iterations: 3 (render1 -> render2, viewed vs nomination photos each time). Note: bowtie/hourglass window artifacts in PNG renders are the shared renderer's painter depth-sort on large wall triangles; glTF opening geometry is planar quads offset from wall.

### Independent review (2026-12-24, not sculptor) — verdict: HELD

Read nomination text cache (`conflation/batch2/cache/82003178-Text.pdf`), viewed nomination photos via pdftoppm, viewed render2, script and metadata; compared footprint/roof/stories/bays/features/material; fixed largest discrepancies in `pipeline/manual/82003178.py`, reran, viewed render3 (render3), iterated once more where render3 showed a defect.

Footprint: HELD - footprint clearly oversized/merged: 524m2, 28.3x21.6m L-polygon vs nomination central block 55'6x24'8 + south wing 35'6x28'8 (~220m2); address evidence 803 Fifth St vs nomination 703 5th Ave, 12.1m from NRHP point. Likely merged adjacent/addition mass in OSM/ML. Single-hip model on it misrepresents two-block hall; do not publish until rematched/split.

Fixes: cupola rebuilt above roof only, smaller louvered shaft+cap+finial to 62ft (was 2.6m ground-to-16.2m tower); eave 10.4->9.6m (basement+2x12ft ceilings), hip steepened ridge 13.9m; west facade corrected to 3 bays (photo #1).

Remaining: two-block massing/bay counts (6x3 + 3x3) unrecoverable on merged polygon.

Metadata: `independentReview` in models/montana/by-gers/945bd021-f6f6-4340-82a7-98951cbbb04c/metadata.json (held=true); model 68385 bytes, 426 triangles. Bowtie/painter artifacts in PNG are renderer depth-sort, not glTF geometry.
