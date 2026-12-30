---
nrhp_ref: '71000677'
nrhp_refs_all:
- '71000677'
name: Episcopal Church of the Good Samaritan
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 700 SW Madison Ave.
gers_id: 8530d380-9b6d-4f18-ab12-23d41fe223e4
status: finished
publishable: true
held_reason: null
lon: -123.26607070666667
lat: 44.564253046666664
eave_height_m: 5.2
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000677.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000677.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000677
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
source_script: pipeline/manual/71000677.py
model_file: models/oregon/benton/models-by-gers/8530d380-9b6d-4f18-ab12-23d41fe223e4.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.26607070666667
  lat: 44.564253046666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f0000006fa69df504d15ec0ab1622f13c4846402c0dfca806d15ec0c36c5dc53d484640cd01278007d15ec0416c9f443a484640ccb96f1008d15ec083893f8a3a4846409170106308d15ec08ff579313948464090b28f5f09d15ec07138f3ab39484640fb4edda609d15ec00d8d278238484640ddd90d9109d15ec07ed23f7738484640969dd9090ad15ec0a9cdee7f36484640081d740907d15ec0c748f6083548464009652b7906d15ec0a2dc6c62374846400fb2d1de05d15ec0e441c41737484640d43dfc4605d15ec0428644903948464086e5cfb705d15ec0a1eaa1c7394846406fa69df504d15ec0ab1622f13c484640
  bbox:
  - -123.2662377
  - 44.5641185
  - -123.2659277
  - 44.5643851
  index_anchor_offset_m: 2.29
---

# 71000677 — Episcopal Church of the Good Samaritan

700 SW Madison Ave., Corvallis, Benton County, Oregon.

Status **finished**. GERS `8530d380-9b6d-4f18-ab12-23d41fe223e4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/71000677.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**71000677 — Episcopal Church of the Good Samaritan, Corvallis**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: frame Gothic cruciform church ~90ft,shiplap,pointed-arch windows,buttresses,rose window over W entry,belfry over crossing with spire,photo NW
Model: eave 5.2 m, total 9.0 m; GERS 8530d380-9b6d-4f18-ab12-23d41fe223e4; Overture footprint area 362 m2, queue height 7.241054058074951, floors 1, match score 73.2. Bespoke script pipeline/manual/71000677.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/71000677.py; models/oregon/by-gers/8530d380-9b6d-4f18-ab12-23d41fe223e4/model.gltf; models/oregon/by-gers/8530d380-9b6d-4f18-ab12-23d41fe223e4/metadata.json; render1; render2; 71000677-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: crossing belfry spire made taller/narrower (TOTAL 9.0->12.8) with rose window per NW photo/Sec7 (belfry over crossing, Greek cross). Regenerated bespoke script (no procedural generator), render3 saved: render3.
