---
nrhp_ref: '85000543'
nrhp_refs_all:
- '85000543'
name: US Post Office--St. John's Station
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 8720 N. Ivanhoe St.
gers_id: d08421d8-2bc1-415f-a8cf-31bca9b7a4f7
status: finished
publishable: true
held_reason: null
lon: -122.75663571428572
lat: 45.590298614285715
eave_height_m: 7.05
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000543.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000543.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000543
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable** (held preserved: false). independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/85000543.py
model_file: models/oregon/multnomah/models-by-gers/d08421d8-2bc1-415f-a8cf-31bca9b7a4f7.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.75663571428572
  lat: 45.590298614285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000006f5864856cb05ec0654117c38bcb464089d4b48b69b05ec0875341a08ecb4640ec4b361e6cb05ec0e42f2dea93cb4640bb48fce56eb05ec07a85aa3d91cb464069acfd9d6db05ec09f950f9c8ecb464015f3bdd06db05ec0e72d686b8ecb46406f5864856cb05ec0654117c38bcb4640
  bbox:
  - -122.7567687
  - 45.5902027
  - -122.756442
  - 45.5904515
  index_anchor_offset_m: 4.2
---

# 85000543 — US Post Office--St. John's Station

8720 N. Ivanhoe St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d08421d8-2bc1-415f-a8cf-31bca9b7a4f7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000543.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Rosette medallions/keystone/eagle transom simplified; rear dock/ramp not modelled
- Overture floors=2 contradicted (1 story+basement)

## Judge / review summary

Review verdicts: Verdict: **publishable** (held preserved: false). independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85000543 US Post Office--St. John's Station, Portland — REVIEW**

Status: **publishable**

Evidence: Substitute (no cache nomination; NOT nomination-photo-reviewed): Oregon Heritage record + architecture summary read, exterior photo viewed. Buff brick single story on granite raised basement, 5-bay Palladian-arch front, teal frieze, terra cotta cornice, flat parapet roof.

Iteration (render1 -> render2, vs substitute photo): Render1 viewed rear; changed to NE front/SE side, inset roof, lowered arches below frieze. Render2 matches photo front.

Gaps/held: Overture floors=2 contradicted (1 story+basement, modelled so); rear windows inferred. No cached nomination Text/Photos in conflation/oregon/cache for this ref and NPS not fetched per instruction; substitute sources labelled in metadata materials. 

Script: `pipeline/manual/85000543.py` · Renders: render1, render2

### Independent review (iteration 3)

Verdict: **publishable** (held preserved: false).

Evidence: Nomination Text read (buff brick/granite base, 2 Palladian each side of arched entry, SE 3, rear 4 + dock 1, terra-cotta cornice/fluted frieze, skylights, SW chimney) + Photos viewed (front, street view). Sculptor had missed cache.

Fixes vs render2: SE facade 2->3 Palladian, side/rear 3->4, dock rear single Palladian; widened Palladian fanlight windows; teal frieze->fluted terra-cotta frieze; added roof skylights + SW brick chimney (total height 8.6 at chimney).

Render3 viewed and checked; remaining gaps: Rosette medallions/keystone/eagle transom simplified; rear dock/ramp not modelled; Overture floors=2 contradicted (1 story+basement).

Renders: render1, render2, render3
