---
nrhp_ref: '89000108'
nrhp_refs_all:
- '89000108'
name: Portland Fire Station No. 23
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1917 SE 7th
gers_id: aff95e90-e4f0-446b-80c3-695048143b37
status: finished
publishable: true
held_reason: null
lon: -122.659118275
lat: 45.509025075
eave_height_m: 7.4
total_height_m: 10.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000108.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000108.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000108
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000108.py
model_file: models/oregon/multnomah/models-by-gers/aff95e90-e4f0-446b-80c3-695048143b37.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.659118275
  lat: 45.509025075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000800000043869f492caa5ec0bc410f1027c14640aec6c8482caa5ec044d72a6629c1464052c543ce31aa5ec056140a6c29c14640b1e485cf31aa5ec00a979f6527c146405210977730aa5ec04b581b6327c146401d70027830aa5ec07b80931227c14640ada6eb892eaa5ec05101e61027c1464043869f492caa5ec0bc410f1027c14640
  bbox:
  - -122.6592902
  - 45.5090046
  - -122.6589529
  - 45.5090766
  index_anchor_offset_m: 2.26
---

# 89000108 — Portland Fire Station No. 23

1917 SE 7th, Portland, Multnomah County, Oregon.

Status **finished**. GERS `aff95e90-e4f0-446b-80c3-695048143b37`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000108.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- SW rear gable addition not separately volumed (footprint notch there; stairwell modelled, addition labelled gap); door 3x7 pane grid simplified to rails; buff colour from text (photo B/W)

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000108 Portland Fire Station No. 23 — REVIEW**

Status: **publishable**

Evidence: Cache Text read (Sec.7) + Photos viewed (eastern elevation, interior pole hole). 2-story masonry, flat roof/parapet, east buff-brick symmetrical facade, 4 glazed wooden doors, two 3-part round-arch windows, bullseye, plaques, projecting cornice/brackets, red/parged sides, rear 3-story stairwell. Footprint 26.3x8.0m, facade 7.9m vs 25ft lot; Overture 7.4m/2fl.

Iteration (render1 -> render2, vs photo/substitute): Render1: stairwell tower too bulky, arched windows short. Render2: stairwell narrowed/lowered to 10.05m total, windows raised; facade reads vs photo (paired arches, bullseye, 4 doors, cornice).

Gaps/held: SW rear gable addition not separately volumed (footprint notch); 3x7 door pane grid simplified to rails; buff colour from text (photo B/W).

Script: `pipeline/manual/89000108.py` · Renders: render1, render2

### Iteration 3 — Independent review (reviewer did not sculpt)
Re-read cache Text Sec.7, viewed Photos pp.1-4 (eastern elevation + interior pole hole) and render2. Largest discrepancies: arched windows too square/low, bullseye oversize, plaques wrong order/size, doors dark without white glazing bars, side walls given a full window rhythm though text says sides concealed/few sash. Fixed: taller 3-part arched windows with mullions, small bullseye between arches, Engine #23 plaque below bullseye and 19 PFD 13 plate above, white door mullions/rails + solid bottom panels, drainpipes, sparse side sash, narrower rear stairwell. Rerun script arg 3, render3 viewed vs eastern-elevation photo: paired arches/bullseye/plaques/cornice/4 glazed doors read correctly. Painter-sort roof fan in PNG is renderer artifact, not glTF geometry.

Metadata: iterations=3, independentReview recorded, renders include render3. Held: no. Verdict: **publishable**.
