---
nrhp_ref: '78002278'
nrhp_refs_all:
- '78002278'
name: Benton County Courthouse
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: NW 4th St. between Jackson and Monroe Sts.
gers_id: 1e8bdad0-0559-4b07-b38a-a9f939a719d8
status: finished
publishable: true
held_reason: null
lon: -123.26237815588235
lat: 44.56528753235294
eave_height_m: 11.5
total_height_m: 21.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002278.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002278.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002278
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
source_script: pipeline/manual/78002278.py
model_file: models/oregon/benton/models-by-gers/1e8bdad0-0559-4b07-b38a-a9f939a719d8.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.26237815588235
  lat: 44.56528753235294
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000220000002a30ae02c6d05ec008ffc7ae594846404d62b59ec6d05ec0d8d64fff59484640adc9ae0fc6d05ec0cb7e82305c484640ffc1d19fc7d05ec06557b5ff5c484640b84082e2c7d05ec03c061a225d484640ff62111ec8d05ec09bfae5385c4846409ed89eb4cbd05ec0d60c5f155e484640aab46a7ccbd05ec0529ed4f25e484640c13b54aecbd05ec058d1d50c5f484640323619faccd05ec0883bcdb85f484640deaaeb50cdd05ec058e542e55f4846405b6d0f8ccdd05ec0e158bcfd5e4846400e15e3fccdd05ec07df5a7435d4846401a64dc1eced05ec0b2ac45555d484640ea0d524bced05ec065e1eb6b5d484640a247e757ced05ec00cdea1725d484640baa0be65ced05ec0d6f8f13c5d484640436dc08cced05ec006c545a45c484640d23eb1a9ced05ec089bd06335c4846400de4349fced05ec07880272d5c484640495ba670ced05ec09bccd3145c48464073ac414eced05ec0661536035c48464031d12005cfd05ec04f3bfc3559484640327b3430cdd05ec04af48d43584846408b3963f3ccd05ec0677dca3159484640b11e5267c9d05ec03ea8305b57484640b1636d9dc9d05ec02752f58656484640a0d0a1c2c7d05ec0ce0c2c915548464011757a39c7d05ec07ac0e1aa57484640fa635a9bc6d05ec08069ac585748464083bd2e68c6d05ec0080500225848464041cea046c6d05ec0bbc3dca4584846409ba3d81bc6d05ec00270a24c594846402a30ae02c6d05ec008ffc7ae59484640
  bbox:
  - -123.2626355
  - 44.5651113
  - -123.2620856
  - 44.5654265
  index_anchor_offset_m: 2.0
---

# 78002278 — Benton County Courthouse

NW 4th St. between Jackson and Monroe Sts., Corvallis, Benton County, Oregon.

Status **finished**. GERS `1e8bdad0-0559-4b07-b38a-a9f939a719d8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002278.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002278 — Benton County Courthouse, Corvallis**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: High Victorian Italianate H-plan courthouse 73x116ft,end blocks 3st+basement centre 2st,granite basement,brick/stucco,central clock tower,photo E front
Model: eave 11.5 m, total 21.0 m; GERS 1e8bdad0-0559-4b07-b38a-a9f939a719d8; Overture footprint area 814 m2, queue height None, floors 7, match score 63.8. Bespoke script pipeline/manual/78002278.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/78002278.py; models/oregon/by-gers/1e8bdad0-0559-4b07-b38a-a9f939a719d8/model.gltf; models/oregon/by-gers/1e8bdad0-0559-4b07-b38a-a9f939a719d8/metadata.json; render1; render2; 78002278-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: clock tower enlarged/heightened toward E entrance pavilion per E photo/Sec7 (tower over pediment, clock block, pyramidal roof). Regenerated bespoke script (no procedural generator), render3 saved: render3.
