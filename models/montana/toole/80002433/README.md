---
nrhp_ref: '80002433'
nrhp_refs_all:
- '80002433'
name: Kevin Depot
state: montana
county: Toole
county_slug: toole
city: Kevin
address: Central Ave. and 1st St.
gers_id: 898a92bb-7b63-4b01-ac50-0307c48ee00c
status: finished
publishable: true
held_reason: null
lon: -111.96756599999999
lat: 48.745466199999996
eave_height_m: 3.3
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002433.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002433.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002433
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: 'Footprint 25.1x8.8m rect vs 24x84ft (7.3x25.6m): length matches, width incl. bay
    zone'
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80002433.py
model_file: models/montana/toole/models-by-gers/898a92bb-7b63-4b01-ac50-0307c48ee00c.gltf
index: models/montana/toole/index.yaml
anchor:
  lon: -111.96756599999999
  lat: 48.745466199999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000007b4b395fecfd5bc0f7915b936e5f4840151e34bbeefd5bc04ef04dd3675f4840394206f2ecfd5bc072fa7abe665f4840a06f0b96eafd5bc04b2025766d5f48407b4b395fecfd5bc0f7915b936e5f4840
  bbox:
  - -111.967696
  - 48.745323
  - -111.967443
  - 48.745562
  index_anchor_offset_m: 20.89
---

# 80002433 — Kevin Depot

Central Ave. and 1st St., Kevin, Toole County, Montana.

Status **finished**. GERS `898a92bb-7b63-4b01-ac50-0307c48ee00c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002433.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 25.1x8.8m rect vs 24x84ft (7.3x25.6m): length matches, width incl. bay zone

## Gaps

- Bay inset into footprint rect (polygon lacks bay projection)
- Sign lettering omitted (no textures)

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80002433 Kevin Depot — manual review (Tier B tranche 3/5)**

Sources: nomination Text + Photos PDFs cache-first in `conflation/batch2/cache/` (sequential fetch, 2s pauses), text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/80002433.py`, footprint-rooted via `_batch2_builder.py` helpers copied/adapted from `90001204.py`. No generic generator, no photo textures.
Packet: `models/montana/by-gers/898a92bb-7b63-4b01-ac50-0307c48ee00c/` (metadata.json + model.gltf). No manifest edit.

View compared: E bay side + gable end vs depot photos.

### Iteration 1 -> 2
Render1 bay on far side; flipped azimuth so bay/doors face camera.
Renders: render1, render2 (viewed vs photos; painter-sort fan artifacts on flat roofs are render-only, glTF is double-sided).

### Remaining gaps / flags
Bay inset (polygon lacks projection); KEVIN lettering omitted.

### Iteration 3 — Independent review (tranche 3, reviewer did not sculpt)
Re-read cache Text PDF, viewed cache Photos PDF pages and render2, checked REVIEW/script/metadata. Largest discrepancy fixed: Square E bay was inset box intersecting roof; made it project E near N third with own low roof and bay windows per photos/text, render azimuth flipped to E-bay photo view.
Rerun with arg 3; render3 (render3) viewed against photos. Metadata updated: iterations=3, independentReview recorded, renders include render3. Held: no.
