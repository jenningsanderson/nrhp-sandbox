---
nrhp_ref: '99001715'
nrhp_refs_all:
- '99001715'
name: Gresham Carnegie Library
state: oregon
county: Multnomah
county_slug: multnomah
city: Gresham
address: 410 N. Main St.
gers_id: 1a9f3921-f222-4d6f-bcfc-5216c099a6db
status: finished
publishable: true
held_reason: null
lon: -122.43065630000001
lat: 45.50053204117647
eave_height_m: 4.2
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001715.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001715.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001715
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/99001715.py
model_file: models/oregon/multnomah/models-by-gers/1a9f3921-f222-4d6f-bcfc-5216c099a6db.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.43065630000001
  lat: 45.50053204117647
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000011000000f3f22a218e9b5ec06fc61ffb0fc046403ad09e268e9b5ec091346e2013c046406ac768788e9b5ec091346e2013c04640e744717d8e9b5ec0cc608c4814c04640408a3a738f9b5ec06120634914c046406909e8748f9b5ec007a74fbc14c04640090fe4ea919b5ec0de27a2ba14c04640a9efa1e9919b5ec07f3f468a12c04640fd321823929b5ec014ff1c8b12c046406e8f392a929b5ec0fe0a3e7210c046406e1c0cd0919b5ec0fe0a3e7210c04640d95c35cf919b5ec028d8da560ec0464010ef94698f9b5ec0931804560ec046403a6e426b8f9b5ec040a4dfbe0ec046407c04487e8e9b5ec0d563b6bf0ec04640f365587b8e9b5ec06fc61ffb0fc04640f3f22a218e9b5ec06fc61ffb0fc04640
  bbox:
  - -122.4307962
  - 45.5004375
  - -122.4305499
  - 45.5006328
  index_anchor_offset_m: 1.31
---

# 99001715 — Gresham Carnegie Library

410 N. Main St., Gresham, Multnomah County, Oregon.

Status **finished**. GERS `1a9f3921-f222-4d6f-bcfc-5216c099a6db`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99001715.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99001715 — Gresham Carnegie Library, Gresham**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 1st Tudor Revival brick Carnegie library,steep shake gable,half-timber/stucco entrance gable W,leaded bay windows N/E,decorative brick panels,photo SW+front
Model: eave 4.2 m, total 8.5 m; GERS 1a9f3921-f222-4d6f-bcfc-5216c099a6db; Overture footprint area 363 m2, queue height 10.6, floors None, match score 74.4. Bespoke script pipeline/manual/99001715.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/99001715.py; models/oregon/by-gers/1a9f3921-f222-4d6f-bcfc-5216c099a6db/model.gltf; models/oregon/by-gers/1a9f3921-f222-4d6f-bcfc-5216c099a6db/metadata.json; render1; render2; 99001715-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: half-timber entrance gable strengthened (larger pediment + trim band) and leaded bay widened per SW photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
