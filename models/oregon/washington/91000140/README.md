---
nrhp_ref: '91000140'
nrhp_refs_all:
- '91000140'
name: Oleson, Ole and Polly, Farmhouse
state: oregon
county: Washington
county_slug: washington
city: Portland
address: 5430 SW. Ames Way
gers_id: 507a96eb-9739-49ba-93df-109dcfc07696
status: finished
publishable: true
held_reason: null
lon: -122.74686994545455
lat: 45.48083978181818
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000140.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000140.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000140
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000140.py
model_file: models/oregon/washington/models-by-gers/507a96eb-9739-49ba-93df-109dcfc07696.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.74686994545455
  lat: 45.48083978181818
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000eab12d03ceaf5ec09b54d91c8cbd464026885f56cdaf5ec0f6076fb488bd46404b671657cbaf5ec096e5907989bd46407a8cf2cccbaf5ec05f3c28cd8bbd46400fd99b73cbaf5ec0a12bb6ee8bbd46403eb95cb3cbaf5ec0f3c7b4368dbd4640a96cb30cccaf5ec0885979138dbd46403e9fb767ccaf5ec08db454de8ebd4640b428a215ceaf5ec0b148b8358ebd4640851acfb1cdaf5ec089450c3b8cbd4640eab12d03ceaf5ec09b54d91c8cbd4640
  bbox:
  - -122.7469534
  - 45.4807344
  - -122.7467859
  - 45.4809225
  index_anchor_offset_m: 5.14
---

# 91000140 — Oleson, Ole and Polly, Farmhouse

5430 SW. Ames Way, Portland, Washington County, Oregon.

Status **finished**. GERS `507a96eb-9739-49ba-93df-109dcfc07696`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000140.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000140 — Oleson, Ole and Polly, Farmhouse (Portland)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/91000140-Text.pdf` / `91000140-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Queen Anne-Eastlake 2st cruciform 40x60ft shiplap, Y-gables, north entry porch+balcony, 2st 3-sided bay, 3 corbelled chimneys; photos N/E.

Model: bespoke `pipeline/manual/91000140.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `507a96eb-9739-49ba-93df-109dcfc07696` (queue area 184 m2, height 8.4, floors None, score 75.9). Eave 6.4 m, total 9.8 m, 2 modelled storey(s), roof form `cross`, front compass 90deg. Per-edge opening panels and features (porch, balcony, bay, chim2) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/91000140.py`; packet `models/oregon/by-gers/507a96eb-9739-49ba-93df-109dcfc07696/` (metadata.json + model.gltf only, 96587 bytes, sha256 74897cb5996d0f56...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: entry porch/balcony token-sized; two-tier porch/balcony + side bay added.

Regenerated from bespoke `pipeline/manual/91000140.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
