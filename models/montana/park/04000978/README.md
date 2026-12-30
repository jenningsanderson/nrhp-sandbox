---
nrhp_ref: 04000978
nrhp_refs_all:
- 04000978
name: Bonnell, Oliver and Lucy, Gothic Arch Roofed Barn
state: montana
county: Park
county_slug: park
city: Clyde Park
address: 247 Shields River Road E
gers_id: 81815a6e-ee0c-4cb1-8092-e2506ddacd9a
status: finished
publishable: true
held_reason: null
lon: -110.49892460000001
lat: 45.7918754
eave_height_m: 3.22
total_height_m: 15.67
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000978.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000978.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000978
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: 'MAJOR: Overture/Esri footprint is 12.1x8.0m, about half the NRHP length (24.38x10.97m).
    Model is the NRHP evidence form centered on and oriented along the footprint long axis, extending
    well beyond the polygon east-west. Overture ML height 3.22m / manifest total 5.88m rejected vs NRHP
    45ft ridge.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/04000978.py
model_file: models/montana/park/models-by-gers/81815a6e-ee0c-4cb1-8092-e2506ddacd9a.gltf
index: models/montana/park/index.yaml
anchor:
  lon: -110.49892460000001
  lat: 45.7918754
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000a3906456ef9f5bc08448861c5be54640109546ccec9f5bc0a81e69705be54640394206f2ec9f5bc0717500c45de54640cd3d247cef9f5bc04d9f1d705de54640a3906456ef9f5bc08448861c5be54640
  bbox:
  - -110.498992
  - 45.791843
  - -110.498828
  - 45.791924
  index_anchor_offset_m: 1.44
---

# 04000978 — Bonnell, Oliver and Lucy, Gothic Arch Roofed Barn

247 Shields River Road E, Clyde Park, Park County, Montana.

Status **finished**. GERS `81815a6e-ee0c-4cb1-8092-e2506ddacd9a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/04000978.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The barn measures 36 feet north/south by 80 feet east/west
- clad with tongue and grove eight inch drop siding and painted white
- Nineteen four-pane awning windows span each side wall
- Each end wall holds a centered large eight by ten feet sliding door
- two narrow vertical windows high on the wall and a lower hay door above the first story entrances
- 80-foot long walls are balloon framed standing approximately 13.5 feet high

## Footprint mismatch

MAJOR: Overture/Esri footprint is 12.1x8.0m, about half the NRHP length (24.38x10.97m). Model is the NRHP evidence form centered on and oriented along the footprint long axis, extending well beyond the polygon east-west. Overture ML height 3.22m / manifest total 5.88m rejected vs NRHP 45ft ridge.

## Gaps

- Arch profile sampled bespoke from NRHP radius/height + photos; not a surveyed curve.
- Cupola positions (third points) and size from photos; total height 15.67m includes cupolas, ridge 13.72m per NRHP.
- East hay-hood form simplified; hay track not modeled.
- White siding renders grey under render shading; material color is near-white.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
