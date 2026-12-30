---
nrhp_ref: '05000641'
nrhp_refs_all:
- '05000641'
name: Auto Freight Transport Building of Oregon and Washington
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1001 SE Water Ave.
gers_id: 76dcd35b-5e25-4be3-8ff8-8edeeeeeebb5
status: finished
publishable: true
held_reason: null
lon: -122.66626707333333
lat: 45.51546893333333
eave_height_m: 15.0
total_height_m: 19.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000641.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000641.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000641
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: publishable. | Verdict: publishable, held=false preserved
    (no demotion). independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/05000641.py
model_file: models/oregon/multnomah/models-by-gers/76dcd35b-5e25-4be3-8ff8-8edeeeeeebb5.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66626707333333
  lat: 45.51546893333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000672b2ff99faa5ec00a12dbdd03c2464044f1cfb1a8aa5ec0d4884ff003c246402daf01b6a8aa5ec0126bf12900c246406b9a779ca2aa5ec0c471851c00c2464089f83da0a2aa5ec0fcaa5ca8fcc14640643090b1a4aa5ec0792865adfcc146404ceec1b5a4aa5ec0630cace3f8c14640e81780a1a2aa5ec07b4e7adff8c14640dcf698a3a2aa5ec0645a9bc6f6c14640068ab37da3aa5ec022991fc9f6c146402f09617fa3aa5ec0292e7d9ef5c14640d3abb7bca8aa5ec04da83baaf5c1464086c954c1a8aa5ec0375e70bcf1c146405b21510da0aa5ec06de7fba9f1c14640672b2ff99faa5ec00a12dbdd03c24640
  bbox:
  - -122.66655
  - 45.5151875
  - -122.666014
  - 45.5157452
  index_anchor_offset_m: 8.4
---

# 05000641 — Auto Freight Transport Building of Oregon and Washington

1001 SE Water Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `76dcd35b-5e25-4be3-8ff8-8edeeeeeebb5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000641.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Window light subdivisions simplified to large industrial panels; concrete colour from B&W photos (dark); pavilion/tower exact plan from footprint bump in courtyard spine

## Judge / review summary

Review verdicts: Verdict: publishable. | Verdict: publishable, held=false preserved (no demotion). independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05000641 Auto Freight Transport Building, Portland — manual review**

Sources: nomination Text+Photos cache read/viewed. U footprint 42x62m vs text 134x200ft, courtyard west — publishable. Contributing service station across Water Ave is separate building, not in this GERS footprint, not modelled (labelled in metadata).
Model: 4-story dark concrete U, parapet raised corners, industrial window grids 3 upper floors, loading bays, east penthouse w/ false buttresses/window/balcony/cartouches, 5-story courtyard elevator tower+clock, glass pavilion, stair tower, NE office block, courtyard docks.
Render1: centroid-fan flat roof failed on U (open top), pavilion blue wedge. Fix: roof slabs over wings/spine, pavilion dark w/ glass front.
Render2 vs photo: U/courtyard/tower/grids match. HeightM 6.23 overridden (4 stories). Gaps: sash subdivisions simplified, colour B&W.
Verdict: publishable.

### Independent review (iteration 3)
Reviewer did not sculpt original. Re-read cached nomination Text, viewed cached Photos (first 3 photo pages), render2, script and metadata.
Largest discrepancy: Upper industrial windows were blank pale panels; photos/text show large steel sash grids (44 lights) as defining feature.
Fix: Added dark steel mullion grid (3 vertical + 2 horizontal bars) over every upper industrial panel on all substantial edges. Reran script with render3 and viewed render3.
Render3: U/courtyard, 3 sash-grid floors, loading bays, courtyard tower/pavilion read. Remaining: exact light count simplified, colour B&W, service station separate/not in footprint.
Verdict: publishable, held=false preserved (no demotion).
