---
nrhp_ref: '10000015'
nrhp_refs_all:
- '10000015'
name: Salem Southern Pacific Railroad Station
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 500 13th Ave. SE
gers_id: c67a5a53-2750-4017-8ecd-1494510a64d8
status: finished
publishable: true
held_reason: null
lon: -123.0282100736842
lat: 44.93234623157895
eave_height_m: 7.6
total_height_m: 8.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000015.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000015.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000015
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/10000015.py
model_file: models/oregon/marion/models-by-gers/c67a5a53-2750-4017-8ecd-1494510a64d8.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.0282100736842
  lat: 44.93234623157895
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000013000000dd8a0e92cfc15ec00256fd005a774640f53f0ae8cfc15ec0ae57a2fd597746408ae8d7d6cfc15ec0d30be31357774640cb924ac2cfc15ec0520b259353774640a2896654cfc15ec0cf882d98537746405490fa46cfc15ec0532b0252517746400858ab76cdc15ec071a0d1675177464020b18284cdc15ec00b73ccc353774640d932cf00cdc15ec01db0abc9537746403e6e090acdc15ec0ab645b6155774640f1ea6690ccc15ec0bca13a6755774640ebe5779accc15ec0f785a11f57774640af40f4a4ccc15ec06721a6e958774640bb021b21cdc15ec0eaa39de458774640f6bea728cdc15ec0ea4141295a7746403d6b6dd0cdc15ec0ae85b4215a77464055c444decdc15ec03c20bf6d5c774640f5e3e59fcfc15ec0b36ac6585c774640dd8a0e92cfc15ec00256fd005a774640
  bbox:
  - -123.0283146
  - 44.9321692
  - -123.0281106
  - 44.9325082
  index_anchor_offset_m: 2.97
---

# 10000015 — Salem Southern Pacific Railroad Station

500 13th Ave. SE, Salem, Marion County, Oregon.

Status **finished**. GERS `c67a5a53-2750-4017-8ecd-1494510a64d8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/10000015.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- REA Depot (1889 Queen Anne baggage remnant, 2nd contributing building) is a separate building south of station and is NOT in this GERS footprint -- not modelled here
- Footprint wider than text central 39ft (porch/canopy included); central block rooted to footprint width

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**10000015 Salem Southern Pacific Railroad Station — REVIEW**

Status: **publishable** (station building; REA depot not in footprint)

Evidence: Nomination text read. Photos PDF `.bad`/not digitized — SUBSTITUTE west-facade photo viewed (Great American Stations/ODOT), labelled; NOT nomination-photo-reviewed. Buff brick Beaux Arts, central pavilion ~25ft, wings ~15ft, 4 Ionic columns, 3 Roman arches, balustrade parapet, east marquise.

Iteration: Render1 central roof open/diagonal fan, grey arch glass, east viewpoint; render2 wing-only roof slabs, cornice strips (no top fan), warm glass, west principal viewpoint (az -60). Render2 vs substitute photo: columns/arches/parapet read correctly; far-side arch tops show through roof in painter render (render artifact).

Gaps/held: REA Depot (2nd contributing building, separate south building) not in this GERS footprint, not modelled. Footprint wider than text 39ft central (porch/canopy included).

Script: `pipeline/manual/10000015.py` · Renders: render1, render2

### Independent review (iteration 3, reviewer did not sculpt) — verdict: publishable, station building only (held=false preserved)

Read cached nomination Text; nomination Photos .bad/not digitized -- labelled SUBSTITUTE Great American Stations/ODOT west-facade page consulted (image fetch returned no viewable image this pass; relied on text + labelled substitute description in metadata, NOT nomination-photo-reviewed); viewed render2, script, metadata.

Fixes: West porch arches/columns were spread to the pavilion ends, deleting the text's flanking blocks: arches/columns inset to porch bays, flanking-block tripartite windows + oculus windows added both ends, east arches respaced to match. Render3 viewed: flanking window/oculus and inset colonnade read.

Remaining: REA Depot (2nd contributing building) separate, not in footprint, not modelled; central depth rooted to footprint incl. porch/canopy vs text 39ft; balustrade segments simplified, far-side arch tops show through roof in painter render (render artifact).

Renders: render1, render2, render3 (painter-sort artifacts in PNG are render-only; glTF double-sided). Metadata iterations=3 with `independentReview`.
