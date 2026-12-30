---
nrhp_ref: '03001476'
nrhp_refs_all:
- '03001476'
name: Portland Buddhist Church
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 312 NW Tenth Ave.
gers_id: 8a7e2650-518f-4efd-9981-5c6a1d7eba47
status: finished
publishable: true
held_reason: null
lon: -122.68095762
lat: 45.5254296
eave_height_m: 12.3
total_height_m: 12.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001476.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001476.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001476
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable (not held). Script `pipeline/manual/03001476.py`,
    renders render1/render2/render3. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/03001476.py
model_file: models/oregon/multnomah/models-by-gers/8a7e2650-518f-4efd-9981-5c6a1d7eba47.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68095762
  lat: 45.5254296
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d8840f8093ab5ec0ba0d0f0643c34640481adcd696ab5ec0b4da0dec42c34640a72215c696ab5ec0513bb2a83ec34640388d486f93ab5ec0c2aedcc13ec34640d8840f8093ab5ec0ba0d0f0643c34640
  bbox:
  - -122.6810815
  - 45.5253497
  - -122.6808737
  - 45.5254829
  index_anchor_offset_m: 2.15
---

# 03001476 — Portland Buddhist Church

312 NW Tenth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8a7e2650-518f-4efd-9981-5c6a1d7eba47`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03001476.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- East lightwell is a recess in text; footprint is rectangle so modelled as shaded recess panel, not cut
- Footprint 16.2m E-W vs text 50ft/15.2m - close, retained as rooted
- Window sash replacements (text) not distinguished

## Judge / review summary

Review verdicts: Verdict: publishable (not held). Script `pipeline/manual/03001476.py`, renders render1/render2/render3. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**03001476 Portland Buddhist Church — manual review**

Verdict: publishable (not held). Script `pipeline/manual/03001476.py`, renders render1/render2/render3.
### Evidence read/viewed
- Nomination text Sec.7: 3-story unreinforced brick, 45x50 ft, cream/white brick west main elevation with recessed centre bay, red brick side/rear, flat roof, wide modillion wood cornice facade only, belt courses per story, segmental arches, raised concrete foundation; south-bay segmental-arched entrance with bracketed portico and union-jack balustrade; large centre/north first-story windows; upper stories identical pair (south) / wider pair (centre) / triple (north), fire escape at north bay; south wall 12 segmental windows; north no upper windows, faded painted sign; east lightwell recess.
- Photos viewed: SW/west facade, entrance portico detail, south wall, context, interiors, skylight.
- Queue: footprint 16.2x14.7 m, heightM 13.2, floors 3, GERS 8a7e2650-518f-4efd-9981-5c6a1d7eba47.
### Model
Red-brick footprint mass with cream west facade overlay, stone foundation band, belt courses, modillion cornice west only to 12.95 m, flat roof slab, exact upper window grouping pair/pair/triple both stories, arched entrance + portico with union-jack balustrade, fire-escape platforms, south segmental windows, north blocked openings + sign panel, east lightwell shading panel.
### Iterations
1. Render1 (az35, SE): west facade hidden; then az305 showed cream overlay buried by slanted footprint west edge (facade read red).
2. Render2 (az305, SW photo viewpoint): cream overlay, openings, cornice, portico and fire escape shifted proud of footprint edge; recess stripe lightened; flat roof slab replaces fan. Vs photo: cream facade vs red south wall, cornice and portico read correctly. Roof diagonal is painter artifact.
### Gaps
- East lightwell is a recess in text but footprint is rectangular; modelled as shaded panel, not cut.
- Footprint 16.2 m E-W vs text 50 ft (15.2 m); retained as rooted.
- Replacement sash not distinguished.

### Independent review (iteration 3)
Reviewer did not sculpt this model. Re-read cache nomination Text (Sec.7), viewed cache Photos packet (contact sheet), render2, script and metadata; fixed largest discrepancy, reran script for render3, viewed render3.
- Verdict: publishable (not held) — preserved.
- Fix: Flat roof read hollow/open with red inner walls — added brick parapet rim + inset roof slab; union-jack balustrade was a solid cream panel — now top/bottom rails + diagonals only; fire-escape solid slabs replaced with open rails+posts; south windows redistributed 5/3/3 per text (4 east 1st + 2 east upper + western stair windows, 12 total) instead of 4/4/4.
- Residual gaps: East lightwell still shaded panel not cut (rectangular footprint); footprint 16.2m vs text 50ft retained; sash replacements not distinguished.
