---
nrhp_ref: '82003722'
nrhp_refs_all:
- '82003722'
name: Macksburg Lutheran Church
state: oregon
county: Clackamas
county_slug: clackamas
city: Canby
address: 10210 S. Macksburg Rd.
gers_id: 022572d4-16b0-44ee-ad5c-248b87165a64
status: finished
publishable: true
held_reason: null
lon: -122.65692265555556
lat: 45.2134553
eave_height_m: 4.3
total_height_m: 14.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003722.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003722.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003722
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: '{''footprintAreaM2'': 661, ''textChurchAreaM2'': 170, ''note'': ''L-shaped polygon:
    north lobe 12.7x24m contains church; south east-west block 27.5x12.8m is parsonage/other buildings,
    not modelled''}'
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/82003722.py
model_file: models/oregon/clackamas/models-by-gers/022572d4-16b0-44ee-ad5c-248b87165a64.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.65692265555556
  lat: 45.2134553
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 01030000000100000009000000287cb60e0eaa5ec0adb882b7519b4640e7ba3a110eaa5ec0ea9a24f14d9b46408538205308aa5ec01a1fc1e84d9b4640fc99305008aa5ec047d96cf6519b4640f61e78c608aa5ec0dc9843f7519b46404301dbc108aa5ec0a3af20cd589b4640d00e13680baa5ec0f6ad7bd0589b464018ec866d0baa5ec0c4fa50b3519b4640287cb60e0eaa5ec0adb882b7519b4640
  bbox:
  - -122.6571086
  - 45.2133151
  - -122.6567574
  - 45.2136479
  index_anchor_offset_m: 1.75
---

# 82003722 — Macksburg Lutheran Church

10210 S. Macksburg Rd., Canby, Clackamas County, Oregon.

Status **finished**. GERS `022572d4-16b0-44ee-ad5c-248b87165a64`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003722.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

{'footprintAreaM2': 661, 'textChurchAreaM2': 170, 'note': 'L-shaped polygon: north lobe 12.7x24m contains church; south east-west block 27.5x12.8m is parsonage/other buildings, not modelled'}

## Gaps

- South block not modelled; shared polygon split/redraw still needed for clean GERS
- Belfry/spire heights photo proportions

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003722 Macksburg Lutheran Church — REVIEW**

Status: **held** (footprint wrong; model itself sculpted to text/photos)

Evidence: Nomination Text Item 7 read and Photos viewed from cache
(1918?, early-1930s, 1981 front/east and rear): Rural Gothic shiplap church,
main volume 26x40 ft, steep gable, four triangular-arch windows per side,
square louvered belfry with four gables, patterned-shingle spire and cross
at the north gable, 1965 25x17 ft board-and-batten narthex with five slit
windows and canopied side entrance, 1929 south addition with blind sides,
two end windows and brick end chimney, concrete foundation.

Iteration (render1 -> render2, vs photos): Render1 side windows were too
tall (arch tops crowded the eave), the south chimney was oversized, the
belfry sat too far back from the north gable, and the cross was near-invisible.
Lowered windows, slimmed/muted chimney, moved belfry to the gable, thickened
cross, segmented roof quads. Render2 matches the white steep-roofed church
with prominent spire and lower end additions in the 1981 photo.

Gaps/held: **Held.** Queue footprint (661 m2) is an L merging the church's
north lobe with a large east-west south block (parsonage/other buildings).
Church modelled only, at text dimensions centred in the north lobe; south
block not modelled. Needs rematch to a church-only footprint before publish.
South-addition length inferred from lobe length minus text main+narthex.

Script: `pipeline/manual/82003722.py` · Renders: render1, render2

### Independent review (render3) — held
Reviewer did not sculpt. Cache nomination Text read + Photos pages rendered/viewed + render2 viewed. Largest: render2 additions nearly main-roof height (1981 photos #3 front/east, #4 rear show narthex and 1929 addition eaves/ridges well below main), side windows rectangular not triangular-arch (Text Item 7), cross floating. Fixed heights, triangular heads, cross, junction roof flaps; render3 viewed vs #3/#4. **Held preserved** — footprint merges church north lobe with parsonage/other south block, needs rematch. Remaining: addition length/spire heights inferred.
Metadata iterations=3, renders render1-3.
