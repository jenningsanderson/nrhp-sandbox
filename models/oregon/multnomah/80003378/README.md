---
nrhp_ref: '80003378'
nrhp_refs_all:
- '80003378'
name: West's Block
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 701--707 SE Grand Ave.
gers_id: 99c4a756-c7a5-4325-9cf9-49f8bd6a9881
status: finished
publishable: true
held_reason: null
lon: -122.66108101428571
lat: 45.51780785714286
eave_height_m: 8.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003378.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003378.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003378
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003378.py
model_file: models/oregon/multnomah/models-by-gers/99c4a756-c7a5-4325-9cf9-49f8bd6a9881.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66108101428571
  lat: 45.51780785714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000d34785564caa5ec06986f99749c246406bb2eb8351aa5ec034cf5b8649c246400c93a98251aa5ec0c3a3e8dc48c246406596f37b51aa5ec0a14f3f0345c24640d1aba69050aa5ec0f44d9a0645c24640978bf84e4caa5ec0d706dd1445c24640d34785564caa5ec06986f99749c24640
  bbox:
  - -122.6612253
  - 45.5177311
  - -122.6609075
  - 45.5178709
  index_anchor_offset_m: 2.2
---

# 80003378 — West's Block

701--707 SE Grand Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `99c4a756-c7a5-4325-9cf9-49f8bd6a9881`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003378.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**West's Block (80003378) — Portland**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2st Italianate brick-veneer wood-frame 48x80ft, E 6-bay segmental-arch 2nd hood moldings, bracketed cornice central pediment modillions, S Alder 8-bay, E shopfronts cast iron, photo E facade
- Model: 2 modelled floors, eave 8.4 m, total 9.6 m, flat roof, principal-facade azimuth 90°
- Root: Overture footprint/GERS `99c4a756-c7a5-4325-9cf9-49f8bd6a9881`, footprint area 377 m², queue height 9.6 m / floors None, match score 79.2 (medium), NRHP point distance 2.2 m
- Bespoke features: storefront; arch; pediment_front(b,FRONT,EAVE,TOTAL+0.5,0.24,0.5); crests(b,FRONT,EAVE,6)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/80003378.py`, render1, render2, `models/oregon/by-gers/99c4a756-c7a5-4325-9cf9-49f8bd6a9881/model.gltf`, `models/oregon/by-gers/99c4a756-c7a5-4325-9cf9-49f8bd6a9881/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: central pediment + bracketed cornice enlarged per Sec7/E photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
