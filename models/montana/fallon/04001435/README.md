---
nrhp_ref: '04001435'
nrhp_refs_all:
- '04001435'
name: Baker Hotel
state: montana
county: Fallon
county_slug: fallon
city: Baker
address: 4 South Main St.
gers_id: 49f3a4df-77fc-4ba1-9727-e65ea9d706a3
status: finished
publishable: true
held_reason: null
lon: -104.27502946
lat: 46.36876108
eave_height_m: 3.57
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001435.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001435.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001435
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint trapezoid (24.3m long, front 14.6m / rear 12.0m) fits convex wider-at-front
    plan well. One-story kitchen addition, white sheds extend beyond straight south/west footprint edges
    (addition documented in text/photos, absent from polygon). ML height 3.57m plainly wrong for two stories
    and rejected; parapet 8.35m by photo proportion vs 14.6m front.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/04001435.py
model_file: models/montana/fallon/models-by-gers/49f3a4df-77fc-4ba1-9727-e65ea9d706a3.gltf
index: models/montana/fallon/index.yaml
anchor:
  lon: -104.27502946
  lat: 46.36876108
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000f4a21b0698115ac0d929b1c6342f47405051f52b9d115ac050b637ae352f4740cdb7f41e9d115ac00a5e995c312f4740acdcb01298115ac00b308738312f4740f4a21b0698115ac0d929b1c6342f4740
  bbox:
  - -104.275218
  - 46.3686896
  - -104.2749038
  - 46.3688257
  index_anchor_offset_m: 2.92
---

# 04001435 — Baker Hotel

4 South Main St., Baker, Fallon County, Montana.

Status **finished**. GERS `49f3a4df-77fc-4ba1-9727-e65ea9d706a3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/04001435.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story brick commercial building
- Constructed of common bond brown brick
- basically rectangular in form, two stories on a slightly raised stone foundation
- built at a slightly convex angle and is wider at the front than at the back
- design incorporates recessed entrances and large panel glass windows with transoms on the street level
- polychromatic band of red and gold butt brick designed in an "x" pattern, and corbelled butt brick bands the top of most of the building

## Footprint mismatch

Footprint trapezoid (24.3m long, front 14.6m / rear 12.0m) fits convex wider-at-front plan well. One-story kitchen addition, white sheds extend beyond straight south/west footprint edges (addition documented in text/photos, absent from polygon). ML height 3.57m plainly wrong for two stories and rejected; parapet 8.35m by photo proportion vs 14.6m front.

## Gaps

- Diamond band colors approximated (cream/dark diamonds) for red/gold butt brick; only 4 material slots
- Blade-sign and painted-sign lettering not modeled
- South ground fenestration behind kitchen addition inferred
- Interiors (Photos pp.17,19,21) not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
