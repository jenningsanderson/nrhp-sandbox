---
nrhp_ref: '74001718'
nrhp_refs_all:
- '74001718'
name: Ascension Episcopal Church and Rectory
state: oregon
county: Union
county_slug: union
city: Cove
address: Church St.
gers_id: d9c8e989-9dcc-46f7-b35e-ec1dedb9dce3
status: finished
publishable: true
held_reason: null
lon: -117.81311714285714
lat: 45.297847385714284
eave_height_m: 5.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001718.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001718.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001718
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
source_script: pipeline/manual/74001718.py
model_file: models/oregon/union/models-by-gers/d9c8e989-9dcc-46f7-b35e-ec1dedb9dce3.gltf
index: models/oregon/union/index.yaml
anchor:
  lon: -117.81311714285714
  lat: 45.297847385714284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000175c188e0c745dc0b9b0242f21a64640ca79b5920c745dc07380608e1ea646400d33349e08745dc0bb46cb811ea64640ae13f29c08745dc02068603f1fa64640eae923f007745dc06129dc3c1fa64640614b34ed07745dc042380b2021a64640175c188e0c745dc0b9b0242f21a64640
  bbox:
  - -117.8132674
  - 45.297806
  - -117.8129838
  - 45.2978877
  index_anchor_offset_m: 1.26
---

# 74001718 — Ascension Episcopal Church and Rectory

Church St., Cove, Union County, Oregon.

Status **finished**. GERS `d9c8e989-9dcc-46f7-b35e-ec1dedb9dce3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001718.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001718 — Ascension Episcopal Church and Rectory, Cove**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: rectangular Gothic church E-W,W vestibule 10x10,4 bays inclined buttresses,steep gable boxed cornice,vent dormers,pointed windows; rectory separate,photo SW+rectory
Model: eave 5.6 m, total 10.0 m; GERS d9c8e989-9dcc-46f7-b35e-ec1dedb9dce3; Overture footprint area 190 m2, queue height 5.997416019439697, floors None, match score 55.0. Bespoke script pipeline/manual/74001718.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/74001718.py; models/oregon/by-gers/d9c8e989-9dcc-46f7-b35e-ec1dedb9dce3/model.gltf; models/oregon/by-gers/d9c8e989-9dcc-46f7-b35e-ec1dedb9dce3/metadata.json; render1; render2; 74001718-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: gabled bellcote at W ridge, rose window and inclined buttress band added; steep gable raised (TOTAL 10.0->11.2) per SW photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
