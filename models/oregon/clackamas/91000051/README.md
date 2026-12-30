---
nrhp_ref: '91000051'
nrhp_refs_all:
- '91000051'
name: Sherrard--Fenton House
state: oregon
county: Clackamas
county_slug: clackamas
city: Lake Oswego
address: 13100 SW Riverside Dr.
gers_id: 93acd1e8-3445-4e52-bc3d-27ca6fc34860
status: finished
publishable: true
held_reason: null
lon: -122.65508683181817
lat: 45.4309242
eave_height_m: 6.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000051.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000051.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000051
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read
    from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000051.py
model_file: models/oregon/clackamas/models-by-gers/93acd1e8-3445-4e52-bc3d-27ca6fc34860.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.65508683181817
  lat: 45.4309242
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001600000028d714c8eca95ec00eec42bd2ab74640507e9c7aeea95ec084d4edec2bb746407afaad42efa95ec0a96e89b729b74640daa95e23eea95ec021d335ee28b746406e0d11dceda95ec0276893c327b7464009b83187eea95ec0fe1c305926b746407a8a1c22eea95ec02840b91226b74640563e703aeea95ec0e72219cd25b74640ce8b135feda95ec017ef6c3425b74640c23c1a3deda95ec0b7e6334525b74640100b1060eca95ec094b42ca924b7464099678066eba95ec045532c6d27b74640752f4157eca95ec0b67e9f1628b74640f27e3738eca95ec0c212b46e28b74640dbe044f4eba95ec09e6ae33e28b74640c3595bc2eba95ec021a523ca28b74640e7012cf2eba95ec0f75388ec28b746406ab5d14aeba95ec073277dc62ab746405e7a4501eca95ec03d2828452bb746401cd0d215eca95ec0f60599092bb746406953758feca95ec0ae9b525e2bb7464028d714c8eca95ec00eec42bd2ab74640
  bbox:
  - -122.6552283
  - 45.4308063
  - -122.6549861
  - 45.431028
  index_anchor_offset_m: 1.06
---

# 91000051 — Sherrard--Fenton House

13100 SW Riverside Dr., Lake Oswego, Clackamas County, Oregon.

Status **finished**. GERS `93acd1e8-3445-4e52-bc3d-27ca6fc34860`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000051.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000051 — Sherrard--Fenton House, Lake Oswego**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st Arts&Crafts white stucco butterfly plan central gable+wings,steep bellcast gambrel,2st polygonal end bays,hip dormers,cutaway entry corners,photo SW/N
Model: eave 6.6 m, total 10.8 m; GERS 93acd1e8-3445-4e52-bc3d-27ca6fc34860; Overture footprint area 264 m2, queue height 9.2, floors 3, match score 79.9. Bespoke features in script: dormers_front(b,FRONT,2,EAVE,TOTAL);bay_front(b,FRONT,2,EAVE,0.18,2.8);bay_front(b,FRONT,2,EAVE,0.82,2.8);chimneys(b,2,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/91000051.py; models/oregon/by-gers/93acd1e8-3445-4e52-bc3d-27ca6fc34860/model.gltf; models/oregon/by-gers/93acd1e8-3445-4e52-bc3d-27ca6fc34860/metadata.json; render1; render2; 91000051-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: central front gable added, tall chimneys raised, oversize windows reduced/densified to casement rhythm. Script pipeline/manual/91000051.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
