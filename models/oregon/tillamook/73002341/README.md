---
nrhp_ref: '73002341'
nrhp_refs_all:
- '73002341'
name: Cape Meares Lighthouse
state: oregon
county: Tillamook
county_slug: tillamook
city: Tillamook
address: Cape Meares, 5 mi. S of Tillamook Bay entrance
gers_id: 2bc6815a-5502-48e1-b079-80b0003e47c3
status: finished
publishable: true
held_reason: null
lon: -123.9783023
lat: 45.48647786666667
eave_height_m: 3.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73002341.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73002341.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73002341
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
source_script: pipeline/manual/73002341.py
model_file: models/oregon/tillamook/models-by-gers/2bc6815a-5502-48e1-b079-80b0003e47c3.gltf
index: models/oregon/tillamook/index.yaml
anchor:
  lon: -123.9783023
  lat: 45.48647786666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000001b9df3539cfe5ec01381ea1f44be46404bae62f19bfe5ec0e386849444be4640f2930fe69bfe5ec0e36cdf4845be464080aa1b399cfe5ec0d0e748d345be46403f8adfb99cfe5ec0476062e245be46400f79701c9dfe5ec0775ac86d45be46406893c3279dfe5ec078746db944be4640d97cb7d49cfe5ec08af9032f44be46401b9df3539cfe5ec01381ea1f44be4640
  bbox:
  - -123.978342
  - 45.486454
  - -123.9782653
  - 45.4865077
  index_anchor_offset_m: 0.35
---

# 73002341 — Cape Meares Lighthouse

Cape Meares, 5 mi. S of Tillamook Bay entrance, Tillamook, Tillamook County, Oregon.

Status **finished**. GERS `2bc6815a-5502-48e1-b079-80b0003e47c3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/73002341.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**73002341 — Cape Meares Lighthouse, Tillamook**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: short conical/octagonal lighthouse tower with attached workroom,cast-iron gallery+balustrade,72-pane lantern,conical metal roof,photo tower+workroom; keeper dwellings separate not in footprint
Model: eave 3.2 m, total 12.4 m; GERS 2bc6815a-5502-48e1-b079-80b0003e47c3; Overture footprint area 28 m2, queue height None, floors 2, match score 72.0. Bespoke script pipeline/manual/73002341.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/73002341.py; models/oregon/by-gers/2bc6815a-5502-48e1-b079-80b0003e47c3/model.gltf; models/oregon/by-gers/2bc6815a-5502-48e1-b079-80b0003e47c3/metadata.json; render1; render2; 73002341-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: gallery/balustrade ring raised to lantern base and attached workroom gable added per S photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
