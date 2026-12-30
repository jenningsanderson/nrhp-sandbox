---
nrhp_ref: '100002309'
nrhp_refs_all:
- '100002309'
name: Livingston Memorial Hospital
state: montana
county: Park
county_slug: park
city: Livingston
address: 504 S. 13th St.
gers_id: 1253d52d-36fb-4554-bb75-b67b6b28dbf4
status: finished
publishable: true
held_reason: null
lon: -110.56930363181819
lat: 45.64931941818182
eave_height_m: 5.78
total_height_m: 5.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002309.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002309.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002309
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'Good fit: 21-pt Overture polygon decomposes into wing boxes matching text wing
    dimensions (admin 41x79ft, surgical 48x84, pediatric 44x80, maternity 44x110, nursing 44x129) in 64deg
    rotated grid; angled hyphens/bump-outs not followed exactly.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100002309.py
model_file: models/montana/park/models-by-gers/1253d52d-36fb-4554-bb75-b67b6b28dbf4.gltf
index: models/montana/park/index.yaml
anchor:
  lon: -110.56930363181819
  lat: 45.64931941818182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000160000006156838b70a45bc09f2e9cb525d346404970d9d770a45bc0ab949ee925d34640cc1d47bd71a45bc01899805f23d3464019fd0d7f72a45bc01d56b8e523d34640d1c0d9f772a45bc0e800778f22d346401220f93974a45bc0fa51c36d23d3464059b2199675a45bc0d8fd19941fd34640e373829172a45bc01508967e1dd34640946ea69d75a45bc0b4d606dd14d34640dd859cad72a45bc0d399c5d512d34640d29b9b8070a45bc06a46abff18d346405c7171546ea45bc02486787f17d34640859f933971a45bc0811da44c0fd34640f735374b6ea45bc035a039460dd34640b8c8e2a36aa45bc03bf6589f17d34640664cc11a67a45bc0196e652e15d34640617b1cbc65a45bc0767e9b0f19d34640ca671e6569a45bc0b67b5e961bd3464069af99d76ca45bc0cdcb61f71dd34640760767a66aa45bc0f3322f2c24d34640441262d36fa45bc03faa61bf27d346406156838b70a45bc09f2e9cb525d34640
  bbox:
  - -110.5696787
  - 45.6488426
  - -110.5687094
  - 45.6496505
  index_anchor_offset_m: 12.34
---

# 100002309 — Livingston Memorial Hospital

504 S. 13th St., Livingston, Park County, Montana.

Status **finished**. GERS `1253d52d-36fb-4554-bb75-b67b6b28dbf4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100002309.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, multi-wing, flat-roofed building of hollow masonry construction
- clad in buff-colored face brick with vertical scoring
- Horizontal window bands surround much of the original building
- Red brick fills the space between the deeply recessed windows in each band
- original curtain wall main entrance is situated in the end of the building's northeast administrative wing
- deep overhanging eave that projects 2' 6" over most original building elevations

## Footprint mismatch

Good fit: 21-pt Overture polygon decomposes into wing boxes matching text wing dimensions (admin 41x79ft, surgical 48x84, pediatric 44x80, maternity 44x110, nursing 44x129) in 64deg rotated grid; angled hyphens/bump-outs not followed exactly.

## Gaps

- Photos PDF fetch returned NPS 'Unknown Asset' PNG placeholder (not a PDF, viewed); TEXT-ONLY sculpt from S7 + photo log, no building photo seen
- Window-band window widths/positions approximated from S7 counts/lengths per elevation; individual three-part sash detail simplified
- Material palette limit (4 materials): red-brick band infill uses 'roof' color, roof membrane slabs use dark accent, limestone/yellow-beige trim is fixed cream
- Hyphens with angled NW elevations, bump-outs/setbacks, interior courtyard detail simplified to wing boxes; ER service bays simplified
- Other resources on block (groundskeeper shed, utility/Home Oxygen, mental health building) not modeled - matched hospital only

## Judge / review summary

_No judge/review summary recorded in index.yaml._
