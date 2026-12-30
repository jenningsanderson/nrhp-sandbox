---
nrhp_ref: '99000703'
nrhp_refs_all:
- '99000703'
name: Rand Ranger Station
state: oregon
county: Josephine
county_slug: josephine
city: Merlin
address: 14335 Galice Rd.
gers_id: 42c4f2fb-ecd7-4ba2-aef2-a5a99ee00687
status: finished
publishable: true
held_reason: null
lon: -123.58436362
lat: 42.597990499999995
eave_height_m: 4.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000703.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000703.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000703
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
source_script: pipeline/manual/99000703.py
model_file: models/oregon/josephine/models-by-gers/42c4f2fb-ecd7-4ba2-aef2-a5a99ee00687.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.58436362
  lat: 42.597990499999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000008a6a5bde66e55ec06633e25d894c4540baaf141365e55ec0e3defc86894c4540d83bed3a65e55ec0e1b8e7548d4c454072569f0667e55ec0640dcd2b8d4c45408a6a5bde66e55ec06633e25d894c4540
  bbox:
  - -123.5844132
  - 42.5979421
  - -123.5842941
  - 42.5980631
  index_anchor_offset_m: 1.57
---

# 99000703 — Rand Ranger Station

14335 Galice Rd., Merlin, Josephine County, Oregon.

Status **finished**. GERS `42c4f2fb-ecd7-4ba2-aef2-a5a99ee00687`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000703.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000703 — Rand Ranger Station, Merlin**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 1.5st wood-frame ranger residence,channel siding,medium wood-shingle gable,large shed dormers front/rear,open eaves,gabled entry porch arched opening tapering columns,2 brick chimneys,photo residence
Model: eave 4.4 m, total 7.4 m; GERS 42c4f2fb-ecd7-4ba2-aef2-a5a99ee00687; Overture footprint area 116 m2, queue height 3.5151641368865967, floors None, match score 67.9. Bespoke script pipeline/manual/99000703.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/99000703.py; models/oregon/by-gers/42c4f2fb-ecd7-4ba2-aef2-a5a99ee00687/model.gltf; models/oregon/by-gers/42c4f2fb-ecd7-4ba2-aef2-a5a99ee00687/metadata.json; render1; render2; 99000703-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: large shed dormer and gabled entry porch enlarged per residence photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
