---
nrhp_ref: '82000596'
nrhp_refs_all:
- '82000596'
name: May, George, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 100 Park Ave.
gers_id: f974ff15-0a8f-4bff-89c0-7a0449b20a20
status: finished
publishable: true
held_reason: null
lon: -114.08462708571429
lat: 46.50886328571429
eave_height_m: 6.75
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000596.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000596.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000596
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 197m2 incl wraparound veranda; main inset, veranda to envelope
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/82000596.py
model_file: models/montana/ravalli/models-by-gers/f974ff15-0a8f-4bff-89c0-7a0449b20a20.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.08462708571429
  lat: 46.50886328571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000b8b475cb69855cc095302eb0224147408802c7af69855cc01d28a6c1234147408dfb45bf6c855cc02f1dce572441474057cede196d855cc043dce6d7204147401245926a69855cc0ae36b522204147407724a82b69855cc0a73ffb9122414740b8b475cb69855cc095302eb022414740
  bbox:
  - -114.084784
  - 46.5087932
  - -114.0845441
  - 46.5089216
  index_anchor_offset_m: 11.21
---

# 82000596 — May, George, House

100 Park Ave., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `f974ff15-0a8f-4bff-89c0-7a0449b20a20`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82000596.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 197m2 incl wraparound veranda; main inset, veranda to envelope

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82000596 May, George, House — manual review**

- GERS: `f974ff15-0a8f-4bff-89c0-7a0449b20a20`  City: Stevensville  Address: 100 Park Ave.
- Script: `pipeline/manual/82000596.py`  Model: `models/montana/by-gers/f974ff15-0a8f-4bff-89c0-7a0449b20a20/model.gltf` (166503 bytes, 1113 tris, eave 6.75m total 10.55m)
- Sources viewed: nomination Text PDF Section 7/description (pdftotext, cache `conflation/batch2/cache/82000596-Text.pdf`) + Photos PDF pages rendered and viewed (cache `conflation/batch2/cache/82000596-Photos.pdf`; Photos PDF pp.1,3,5 exterior SW/W/S; interiors pp.7-11 not used for massing). No text-only/substitute: both PDFs fetched 200, cache-first sequential.
- Renders: render1, render2 in ``; iterations=2.
- Held: False (publishable)

### Evidence
- Text: 2st neo-classical frame cream, concrete block half-basement, gable roof, fanlights 3 gable ends, 3 bay windows, colonnaded veranda 12 pillars wraps 3 sides balustrade, 2nd north porch 5 pillars, kitchen 7 arched windows S/E, double-stack chimney
- Photos SW/W/S viewed: cream cross-gabled, fanlight+diamond attic, wraparound veranda pillars/rail, bays

### Iteration (render vs photo)
Render1 SE hid west veranda, chimney oversized (reduced); render2 az205 W/S: wraparound veranda pillars/rail, cross gable fanlight, bays vs W/SW photos.
Render2 viewed and compared with nomination photo(s); largest discrepancies fixed above. Remaining differences are simplification, not massing.

### Footprint / mismatch
Footprint 197m2 incl wraparound veranda; main inset, veranda to envelope

### Gaps / inference (labeled)
- Ornate pillar/balustrade detail simplified; diamond attic windows as fanlight panels
- Barn/garage contributing outbuildings outside footprint omitted
- Height: 2st + attic cross gables from text/photos; Overture height 6.17m approx eave

### Independent review tranche 4 (2026-12-27, reviewer did not sculpt)

- Verdict: **fixed** — publishable; cache text read (`conflation/batch2/cache/82000596-Text.pdf`), photos + render2 viewed, script/metadata challenged.
- Footprint fit: 197m2 incl wraparound veranda fits main+veranda; publishable
- Largest discrepancies fixed: Curved SW veranda corner + round pillars added (photo wraparound); Diamond attic windows + arched bay sash; double-stack chimney as two flues; Veranda balusters via porch helper; 2nd-porch roof thinned.
- Render3: render3 (az205, z-buffer via _independent_review_helpers.render_z; viewed and iterated — painter render hid columns/panels, prism segment bug fixed in _t4_helpers).
- Remaining gaps: Ornate pillar/balustrade detail simplified.
- Output: model.gltf 231883 bytes, 1567 tris, eave 6.75m total 10.3m; metadata iterations=3, independentReview+gaps recorded.
