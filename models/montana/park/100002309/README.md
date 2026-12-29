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
lon: -110.5691911
lat: 45.6492408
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
