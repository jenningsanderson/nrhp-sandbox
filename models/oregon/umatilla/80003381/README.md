---
nrhp_ref: '80003381'
nrhp_refs_all:
- '80003381'
name: Bowman Hotel
state: oregon
county: Umatilla
county_slug: umatilla
city: Pendleton
address: 17 SW Frazer Ave.
gers_id: 68740935-092f-4cad-bbde-fd6bc23ddf58
status: finished
publishable: true
held_reason: null
lon: -118.78644101111111
lat: 45.66998261111112
eave_height_m: 11.4
total_height_m: 13.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003381.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003381.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003381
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
source_script: pipeline/manual/80003381.py
model_file: models/oregon/umatilla/models-by-gers/68740935-092f-4cad-bbde-fd6bc23ddf58.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -118.78644101111111
  lat: 45.66998261111112
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000b1df13eb54b25dc0d2c20a5cc3d54640fe65529e54b25dc04ffe9364c2d54640b1ae658d55b25dc0bb8674d3c1d546402d8892da55b25dc03d4bebcac2d54640073eab715bb25dc0ebfcdb65bfd54640a897ce3d5ab25dc0e2ea0088bbd54640deec6a4d4eb25dc0fc5b5da9c2d546408487c4984fb25dc011a62897c6d54640b1df13eb54b25dc0d2c20a5cc3d54640
  bbox:
  - -118.7868313
  - 45.6697855
  - -118.7860292
  - 45.670123
  index_anchor_offset_m: 5.32
---

# 80003381 — Bowman Hotel

17 SW Frazer Ave., Pendleton, Umatilla County, Oregon.

Status **finished**. GERS `68740935-092f-4cad-bbde-fd6bc23ddf58`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003381.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Bay count photo-counted approx 33 south/6 east (perspective); porte-cochere omitted as documented gone; heights estimated; independent review doubled bay density, added pilasters/tripartite centre, lowered crest, ear-clipped roof so north notch is open
- Render1/2 iteration in REVIEW.md

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003381 Bowman Hotel, Pendleton — PUBLISHABLE**

### Evidence
Substitute Pendleton tour/Wikipedia (cache absent, NPS not fetched/opened, NOT photo-reviewed): 1906 3-story 50x200ft red brick, long south facade, central pilastered bay + triangular crest, tripartite centre windows, arched portal, belt courses, classical cornice, mission-tile parapet. Footprint 61.6x14.4m matches.

### Iterations (render1 viewed, fixed, render2 viewed)
Render1 AZ showed north -> flipped to south facade. Render2 portal trim covered door -> recessed; centre bay/crest/portal and 17-bay rhythm read.

### Gaps
Bay count estimated not photo-counted; porte-cochere omitted as documented gone; heights estimated.

Script: pipeline/manual/80003381.py; renders render1 / render2. No manifest/progress edits.

### Independent review (render3)
PUBLISHABLE. Nomination Text+Photos read/viewed. Fixes: south bays 17->~33 photo-counted narrow bays (3rd arcuated/2nd trabeated), strip pilasters between bays (two-story arcade), centre tripartite windows emphasised, east/west ends 3->6 bays, crest 13.9->13.15m low triangular, roof ear-clipped to polygon so north lightwell notch is open (fan roof covered it). Render3 viewed: dense arcade rhythm, centre bay/portal read.
