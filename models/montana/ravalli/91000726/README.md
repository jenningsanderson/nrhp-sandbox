---
nrhp_ref: '91000726'
nrhp_refs_all:
- '91000726'
name: Bitter Root Cooperative Creamery
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 3730 Eastside Hwy.
gers_id: 2c14e7ea-e664-4262-8f99-53ffcf9c7848
status: finished
publishable: true
held_reason: null
lon: -114.08208451428571
lat: 46.512350285714284
eave_height_m: 4.85
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000726.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000726.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000726
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 961m2 is whole merged complex (1911+connector+1920+sheds), not single
    building; composed as 3 parts inside envelope
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000726.py
model_file: models/montana/ravalli/models-by-gers/2c14e7ea-e664-4262-8f99-53ffcf9c7848.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.08208451428571
  lat: 46.512350285714284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000700000015ad37c53e855cc01ec6a4bf974147406b08331246855cc0e8f46162984147405339927046855cc0d474875e9041474004594fad3e855cc0104bb9b18f414740da9486753e855cc0552d8e6f94414740d419ceeb3e855cc0e4e7757a9441474015ad37c53e855cc01ec6a4bf97414740
  bbox:
  - -114.0824243
  - 46.5121977
  - -114.0819372
  - 46.5124629
  index_anchor_offset_m: 40.16
---

# 91000726 — Bitter Root Cooperative Creamery

3730 Eastside Hwy., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `2c14e7ea-e664-4262-8f99-53ffcf9c7848`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000726.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 961m2 is whole merged complex (1911+connector+1920+sheds), not single building; composed as 3 parts inside envelope

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000726 Bitter Root Cooperative Creamery — manual review**

- GERS: `2c14e7ea-e664-4262-8f99-53ffcf9c7848`  City: Stevensville  Address: 3730 Eastside Hwy.
- Script: `pipeline/manual/91000726.py`  Model: `models/montana/by-gers/2c14e7ea-e664-4262-8f99-53ffcf9c7848/model.gltf` (164923 bytes, 1096 tris, eave 4.85m total 9.05m)
- Sources viewed: nomination Text PDF Section 7/description (pdftotext, cache `conflation/batch2/cache/91000726-Text.pdf`) + Photos PDF pages rendered and viewed (cache `conflation/batch2/cache/91000726-Photos.pdf`; Photos PDF pp.1,3 (1911 N/E, 1920 S/E)). No text-only/substitute: both PDFs fetched 200, cache-first sequential.
- Renders: render1, render2 in ``; iterations=2.
- Held: False (publishable)

### Evidence
- Text: 1911 N 1st gable 32x108ft rock-faced concrete block gray, corrugated roof, 2 pressed-metal ventilators, round chimney W, north gabled wall dormer + 6 windows; connector asbestos/brick loading dock; ca1920 S 2st brick corbelled cornice low gable relieving-arch windows, loading shed E, south pilasters
- Photos N/E 1911 + S/E 1920 viewed: long gable concrete block w/ dormer+ventilators, 2st brick w/ low gable

### Iteration (render vs photo)
Render1 hid north facade; render2 az185 north: 1911 concrete block dormer/windows/ventilators, connector, 1920 brick behind vs N/E photo. Complex footprint labeled.
Render2 viewed and compared with nomination photo(s); largest discrepancies fixed above. Remaining differences are simplification, not massing.

### Footprint / mismatch
Footprint 961m2 is whole merged complex (1911+connector+1920+sheds), not single building; composed as 3 parts inside envelope

### Gaps / inference (labeled)
- Connector is noncontributing post-1944, modeled as found and labeled
- Infilled/plywood-covered openings shown as panels; block texture simplified
- Height: 1911 1st gable 32x108ft documented; 1920 2st; ventilator tops highest; Overture height 5.58m complex average approx

### Independent review tranche 4 (2026-12-27, reviewer did not sculpt)

- Verdict: **fixed** — publishable; cache text read (`conflation/batch2/cache/91000726-Text.pdf`), photos + render2 viewed, script/metadata challenged.
- Footprint fit: 961m2 merged complex = 1911+connector+1920+sheds as documented; publishable as complex, not single building
- Largest discrepancies fixed: Block coursing horizontal (was vertical stripes); Wall dormer flush/enlarged; ventilators taller with louver ring; 1920 cornice slab removed, south ground-floor windows added.
- Render3: render3 (az185, z-buffer via _independent_review_helpers.render_z; viewed and iterated — painter render hid columns/panels, prism segment bug fixed in _t4_helpers).
- Remaining gaps: Merged-complex footprint: connector/sheds modeled as found, noncontributing labeled.
- Output: model.gltf 184510 bytes, 1232 tris, eave 4.85m total 9.3m; metadata iterations=3, independentReview+gaps recorded.
