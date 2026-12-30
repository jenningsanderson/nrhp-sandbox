---
nrhp_ref: '87000339'
nrhp_refs_all:
- '87000339'
name: Dayton High School
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 801 Ferry St.
gers_id: 7e9a8eb1-7304-47a5-81cc-876b138fe7c3
status: finished
publishable: true
held_reason: null
lon: -123.08449221538461
lat: 45.21640471538462
eave_height_m: 5.1
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000339.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000339.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000339
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint includes additions/gym beyond historic core; SE historic front identified
    by text facing + photo
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: PUBLISHABLE with mismatch label. | Verdict: PUBLISHABLE with
    footprintMismatch label (whole complex incl. additions/gym; not held - name/address/footprint are
    the school, historic SE front identified). independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87000339.py
model_file: models/oregon/yamhill/models-by-gers/7e9a8eb1-7304-47a5-81cc-876b138fe7c3.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.08449221538461
  lat: 45.21640471538462
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000009660ccf165c55ec00caf2479ae9b4640933f733161c55ec0c2604898b39b464086600b3062c55ec0c1b6346db59b4640284701a260c55ec09c645012b79b46406de11ef065c55ec074ac9c07c19b46405dbcc4fd6cc55ec0a1a58691b99b46405998cf0369c55ec03adf991ab29b4640236530eb6ac55ec0ed331df0af9b46407ae3a4306fc55ec049c21957b79b4640e933565172c55ec039639813b49b464016139b8f6bc55ec0bc9a971ea89b4640a18fe85468c55ec06d4d04bbab9b46409660ccf165c55ec00caf2479ae9b4640
  bbox:
  - -123.0851024
  - 45.2160681
  - -123.084023
  - 45.2168283
  index_anchor_offset_m: 11.82
---

# 87000339 — Dayton High School

801 Ferry St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `7e9a8eb1-7304-47a5-81cc-876b138fe7c3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000339.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes additions/gym beyond historic core; SE historic front identified by text facing + photo

## Gaps

- Footprint is whole current complex incl. non-historic additions/gym (3235m2); historic SE front + pavilion modelled in detail, rear/addition massing at uniform 1-story eave - gym volume not distinguished in queue data
- Overture heightM 5.44 approx eave+parapet, consistent; pavilion 8.8m + gable ridge 7.3m from photo proportion/text gable roof, ridge orientation inferred parallel to SE front
- Lettering not modelled (no textures)

## Judge / review summary

Review verdicts: Verdict: PUBLISHABLE with mismatch label. | Verdict: PUBLISHABLE with footprintMismatch label (whole complex incl. additions/gym; not held - name/address/footprint are the school, historic SE front identified). independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000339 Dayton High School — REVIEW**

Sources: Text (2pp inventory form) read, Photos (1p) viewed. Footprint 3235m2 = whole current complex incl. additions/gym; GERS 7e9a8eb1-7304-47a5-81cc-876b138fe7c3.
Model: 1-story red brick footprint-rooted, concrete foundation, soldier cornice, parapet-hidden roof, tall SE windows, stepped Art Deco entrance pavilion (lettering not modelled), entry+transom, flagpole.
Render1: azimuth showed rear, pavilion lost. Fixed az340, pavilion enlarged; slit-window boxes removed (floating artifact).
Render2 vs photo: SE front + stepped pavilion read correctly at complex scale; one interior-wall/painter artifact on roof. Gaps: gym volume/additions not distinguished; footprintMismatch labelled in metadata.
Verdict: PUBLISHABLE with mismatch label.

### Independent review (iteration 3, 2026-12-27; reviewer did not sculpt)
Re-read cache Text, viewed Photos, render2, script and metadata.
Largest discrepancy: Flat roof slab contradicted text gable roof partially hidden by stepped south parapet; entrance pavilion underscaled vs photo, no lettering band/chevron canopy/slit windows.
Fix: Added pitched gable roof (ridge 7.3m, inferred parallel to SE front, labelled) behind parapet over SE historic front strip; enlarged stepped pavilion to 8.8m, added lettering band (no texture), chevron canopy slab, flanking slit windows.
Render3 viewed: fix reads correctly at render scale; remaining painter-sort artifacts in the 2D preview (far-wall/roof triangles) are preview artifacts, not added geometry. Gaps/held status in metadata unchanged except as noted.
Verdict: PUBLISHABLE with footprintMismatch label (whole complex incl. additions/gym; not held - name/address/footprint are the school, historic SE front identified).
