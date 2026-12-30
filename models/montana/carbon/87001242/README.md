---
nrhp_ref: '87001242'
nrhp_refs_all:
- '87001242'
name: Hough, Raymond, House
state: montana
county: Carbon
county_slug: carbon
city: Bridger
address: 312 S. Second
gers_id: dea198f1-6e6b-462a-92a4-6681bb91c274
status: finished
publishable: true
held_reason: null
lon: -108.91596945714286
lat: 45.2930991
eave_height_m: 4.72
total_height_m: 10.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001242.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001242.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001242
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
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001242.py
model_file: models/montana/carbon/models-by-gers/dea198f1-6e6b-462a-92a4-6681bb91c274.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.91596945714286
  lat: 45.2930991
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000007000000f792c6689d3a5bc05cab3dec85a54640d1f2f22aa13a5bc07a200d0286a546400daf7f32a13a5bc069a7e67283a54640dea34808a03a5bc0c3aa306c83a54640d282610aa03a5bc0bd91d49d82a54640f18dd7729d3a5bc04619bb8e82a54640f792c6689d3a5bc05cab3dec85a54640
  bbox:
  - -108.9160887
  - 45.2930468
  - -108.9158575
  - 45.2931521
  index_anchor_offset_m: 1.42
---

# 87001242 — Hough, Raymond, House

312 S. Second, Bridger, Carbon County, Montana.

Status **finished**. GERS `dea198f1-6e6b-462a-92a4-6681bb91c274`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001242.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- irregularly shaped, wood frame, clapboard-sided two story residence combines elements of the Queen Anne and Colonial Revival styles
- house is of a basic rectangular plan with a hipped roof
- gable roofed two story polygonal bay projects in the front (east) facade, a one story polygonal bay on the south facade, and a one story gable roofed projection to the rear
- commodious, clipped-corner porch wraps around the front (east) and south facades
- porch apron is framed in and covered with wooden shingles and the roof is supported by Doric columns
- Concrete steps lead up to the front oval glass, wooden door

## Gaps

- Single front photo (looking west); north/west/rear fenestration inferred from text + footprint. South polygonal bay and rear gable projection modeled from text, not photographed.
- ML footprint 190 m2 exceeds documented 1,210 sq ft/floor + 532 sq ft porch (~161 m2); model kept within footprint extents but main block sized from text/photo. ML height 4.72 m rejected; eave 6.6 m / ridge 9.4 m / gable 9.8 m inferred.
- Clapboard color light/white from B/W photo (not stated in text); black sash and black roof are documented. Oval door glass simplified to oval accent; diamond windows simplified to small squares.
- Non-contributing rear garage not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
