---
nrhp_ref: 09000531
nrhp_refs_all:
- 09000531
name: Iron Workers' Cottage
state: oregon
county: Clackamas
county_slug: clackamas
city: Lake Oswego
address: 40 Wilbur St.
gers_id: 9f9660c6-9ba8-4c76-9c79-8b212c6e886c
status: finished
publishable: true
held_reason: null
lon: -122.66337784444444
lat: 45.412796344444445
eave_height_m: 3.0
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000531.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000531.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000531
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/09000531.py
model_file: models/oregon/clackamas/models-by-gers/9f9660c6-9ba8-4c76-9c79-8b212c6e886c.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.66337784444444
  lat: 45.412796344444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000029bb4f4475aa5ec06e15c440d7b44640887bd1c375aa5ec0e7994d36d4b446404d0a986574aa5ec0ab538ac2d3b4464065ab26e373aa5ec0c289e8d7d6b4464065355d4f74aa5ec02df823fbd6b44640a7dfcf3a74aa5ec0e5bbef73d7b44640be07f9ea74aa5ec0035fd1add7b44640dc7cc80075aa5ec027214729d7b4464029bb4f4475aa5ec06e15c440d7b44640
  bbox:
  - -122.6634378
  - 45.4127124
  - -122.6633232
  - 45.412832
  index_anchor_offset_m: 3.33
---

# 09000531 — Iron Workers' Cottage

40 Wilbur St., Lake Oswego, Clackamas County, Oregon.

Status **finished**. GERS `9f9660c6-9ba8-4c76-9c79-8b212c6e886c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/09000531.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- Substitute/text-only source labelled in evidence/materials; not nomination-photo reviewed

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Iron Workers' Cottage (09000531) — Lake Oswego**

- Verdict: **publishable**
- Source: Nomination Text PDF with embedded photos viewed (Photos PDF not digitized/placeholder)
- Evidence: 1st vernacular front-gable N drop-lap box construction, moderately pitched comp roof, central brick chimney, shed lean-to S rear, shed porch 9x6, 4/4 sash; photos embedded in Text PDF, Photos PDF not digitized
- Model: 1 modelled floors, eave 3.0 m, total 5.9 m, gable roof, principal-facade azimuth 0°
- Root: Overture footprint/GERS `9f9660c6-9ba8-4c76-9c79-8b212c6e886c`, footprint area 77 m², queue height None m / floors None, match score 79.4 (medium), NRHP point distance 1.6 m
- Bespoke features: porch_front(b,FRONT,0.75,1.7,2.5,3); chimneys(b,1,TOTAL)
- Render1 → render2: Render1 gable axis wrong for front-gable cottage; ridge axis forced north-south.
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/09000531.py`, render1, render2, `models/oregon/by-gers/9f9660c6-9ba8-4c76-9c79-8b212c6e886c/model.gltf`, `models/oregon/by-gers/9f9660c6-9ba8-4c76-9c79-8b212c6e886c/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and embedded nomination photos in Text PDF viewed; render2 compared side-by-side.
Largest discrepancy fix: front-gable roof lowered (TOTAL 5.9->5.0), small shed porch without tall posts per embedded photos/Sec7 20x34ft. Regenerated bespoke script (no procedural generator), render3 saved: render3.
