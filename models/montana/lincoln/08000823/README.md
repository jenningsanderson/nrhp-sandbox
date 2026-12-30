---
nrhp_ref: 08000823
nrhp_refs_all:
- 08000823
name: Libby High School
state: montana
county: Lincoln
county_slug: lincoln
city: Libby
address: SW. corner of Mineral Ave. and E. Lincoln Blvd.
gers_id: 20a9e9f8-7442-4a37-b516-b6a676326556
status: finished
publishable: true
held_reason: null
lon: -115.5535345
lat: 48.39087854
eave_height_m: 8.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000823.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000823.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000823
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 36x14m rect = main block only vs T-shaped school+wing; rooted, flagged,
    not held (correct building, partial polygon)
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/08000823.py
model_file: models/montana/lincoln/models-by-gers/20a9e9f8-7442-4a37-b516-b6a676326556.gltf
index: models/montana/lincoln/index.yaml
anchor:
  lon: -115.5535345
  lat: 48.39087854
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000885b4fbe6ae35cc0c8c0f000053248401245926a69e35cc0a2201dc308324840f02774a870e35cc07661b5430d324840663e31fc71e35cc09c01898109324840885b4fbe6ae35cc0c8c0f00005324840
  bbox:
  - -115.5538321
  - 48.3907777
  - -115.5533091
  - 48.3910298
  index_anchor_offset_m: 26.51
---

# 08000823 — Libby High School

SW. corner of Mineral Ave. and E. Lincoln Blvd., Libby, Lincoln County, Montana.

Status **finished**. GERS `20a9e9f8-7442-4a37-b516-b6a676326556`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08000823.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 36x14m rect = main block only vs T-shaped school+wing; rooted, flagged, not held (correct building, partial polygon)

## Gaps

- TEXT-ONLY/SUBSTITUTE: Photos PDF not digitized; used Text-PDF historic photos
- T stem + gym/auditorium wing absent from footprint, not modeled; pavilion inset

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**08000823 Libby High School — manual review (Tier B tranche 3/5)**

Sources: nomination Text + Photos PDFs cache-first in `conflation/batch2/cache/` (sequential fetch, 2s pauses), text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/08000823.py`, footprint-rooted via `_batch2_builder.py` helpers copied/adapted from `90001204.py`. No generic generator, no photo textures.
Packet: `models/montana/by-gers/20a9e9f8-7442-4a37-b516-b6a676326556/` (metadata.json + model.gltf). No manifest edit.

View compared: SUBSTITUTE: Photos PDF undigitized; Text-PDF historic photos + text.

### Iteration 1 -> 2
Render1 flat-roof fan artifact; flat slab, belt/cornice bands, entrance pavilion.
Renders: render1, render2 (viewed vs photos; painter-sort fan artifacts on flat roofs are render-only, glTF is double-sided).

### Remaining gaps / flags
Text-only/substitute label; T stem + gym wing absent from footprint, flagged not held.

### Iteration 3 — Independent review (tranche 3, reviewer did not sculpt)
Re-read cache Text PDF, viewed embedded Text-PDF historic/2006 photos (Photos PDF undigitized, substitute) and render2, checked REVIEW/script/metadata. Largest discrepancy fixed: Entrance pavilion was inset/flush and windows 9 singles; pavilion now out-stepped with stepped sandstone parapet/portal/steps, N/S windows grouped in wider pairs per embedded Text-PDF photos, render azimuth flipped toward N pavilion. Substitute/text-only label retained (Photos PDF undigitized).
Rerun with arg 3; render3 (render3) viewed against photos. Metadata updated: iterations=3, independentReview recorded, renders include render3. Held: no.
