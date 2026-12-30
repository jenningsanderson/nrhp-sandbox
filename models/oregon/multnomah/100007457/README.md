---
nrhp_ref: '100007457'
nrhp_refs_all:
- '100007457'
name: Mt. Olivet Baptist Church
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1734 NE 1st Ave.
gers_id: 0b6afb9d-e996-4f83-9ba0-d6053f6965d5
status: finished
publishable: true
held_reason: null
lon: -122.66440499000001
lat: 45.53560359
eave_height_m: 5.3
total_height_m: 9.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007457.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007457.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007457
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable, held=false preserved. SUBSTITUTE SHPO text re-read
    independently; nomination photos NOT viewed, not claimed. T footprint + NW castellated tower match
    text. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100007457.py
model_file: models/oregon/multnomah/models-by-gers/0b6afb9d-e996-4f83-9ba0-d6053f6965d5.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66440499000001
  lat: 45.53560359
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a000000ecb078a084aa5ec06243dc4191c446408bcd7d2887aa5ec06243dc4191c446408bcd7d2887aa5ec052cab5b28ec44640c0536ddc87aa5ec052cab5b28ec44640c0536ddc87aa5ec06028bbf48ac44640b6589b1084aa5ec06028bbf48ac44640b6589b1084aa5ec0ab15b71b8ec44640b6589b1084aa5ec052cab5b28ec44640ecb078a084aa5ec052cab5b28ec44640ecb078a084aa5ec06243dc4191c44640
  bbox:
  - -122.6645423
  - 45.5354906
  - -122.6643106
  - 45.5356829
  index_anchor_offset_m: 7.36
---

# 100007457 — Mt. Olivet Baptist Church

1734 NE 1st Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `0b6afb9d-e996-4f83-9ba0-d6053f6965d5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100007457.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Photo-unverified: tower size/height, roof pitch, stained-glass colours inferred from text; parapeted gable detail simplified
- Independent review render2->3: E/W gable ends per substitute SHPO text: one large central stained window, rectangular side bays (W north bay bricked-in stone panel), buff buttresses dividing ends into 3 bays (was 3 equal arched panels + corner slabs); tower narrow arched window added between transom and bell opening. Remaining: Photo-unverified tower/roof pitch/colours; parapeted gables, S/E stucco cladding simplified.

## Judge / review summary

Review verdicts: Verdict: Publishable, held=false preserved. SUBSTITUTE SHPO text re-read independently; nomination photos NOT viewed, not claimed. T footprint + NW castellated tower match text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100007457 Mt. Olivet Baptist Church (Portland) — MANUAL REVIEW**

Publishable (held=false). GERS 0b6afb9d-e996-4f83-9ba0-d6053f6965d5, T footprint 334 m², heightM 7.6 adopted as ridge.
SUBSTITUTE SOURCE: NPS cache Text/Photos .bad (not digitized). Oregon SHPO nomination copy MP100007457 read via web (heritagedata.prd.state.or.us). Nomination photos NOT viewed — never claimed photo-reviewed.
Evidence (text): 1923 Romanesque Revival, T-plan, medium-gray brick, buff quoins/buttresses/surrounds/water table, concrete daylight basement, cross-gabled parapeted roof, castellated NW tower with primary entrance + bell openings, round-arched stained glass all facades (large gable windows N/E/W, 3 S), chimney near E end of S gable.
Iterations: render1 windows/buttresses oversized tan slabs, chimney pale; render2 narrower arched panels, wall-colour buttresses/chimney, cross-gable + tower read vs text description.
Gaps: photo-unverified tower size/height (9.45 m), roof pitch, colours; parapeted gable detail simplified; non-contributing shed omitted.

### INDEPENDENT REVIEW (render3)
Reviewer did not sculpt. Cache Text re-read; Photos viewed where digitized, labelled SHPO substitute re-read where cache .bad (photos NOT viewed there). Render2/script/REVIEW/metadata checked.
Largest fix: E/W gable ends per substitute SHPO text: one large central stained window, rectangular side bays (W north bay bricked-in stone panel), buff buttresses dividing ends into 3 bays (was 3 equal arched panels + corner slabs); tower narrow arched window added between transom and bell opening.
Verdict: Publishable, held=false preserved. SUBSTITUTE SHPO text re-read independently; nomination photos NOT viewed, not claimed. T footprint + NW castellated tower match text.
Remaining gaps: Photo-unverified tower/roof pitch/colours; parapeted gables, S/E stucco cladding simplified.
Iterations: 3. Renders: render1, render2, render3.
