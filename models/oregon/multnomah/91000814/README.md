---
nrhp_ref: '91000814'
nrhp_refs_all:
- '91000814'
name: Greenwood, Frederick and Grace, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 248 SW. Kingston Ave.
gers_id: dcf5e535-0c21-43e1-b855-c9b8f7804724
status: finished
publishable: true
held_reason: null
lon: -122.7064544
lat: 45.521778786666665
eave_height_m: 6.4
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000814.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000814.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000814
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
source_script: pipeline/manual/91000814.py
model_file: models/oregon/multnomah/models-by-gers/dcf5e535-0c21-43e1-b855-c9b8f7804724.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.7064544
  lat: 45.521778786666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000f698486936ad5ec0236d3e09c7c24640bb1006f934ad5ec0ca69f40fc7c246406829b40735ad5ec0af0f4647cdc2464002a3265536ad5ec09dd26641cdc24640a383e45336ad5ec0d9d6aab8ccc24640c0c469d237ad5ec032daf4b1ccc24640434761cd37ad5ec02df5e27acac2464061bfcc1c37ad5ec081f33d7ecac2464002a08a1b37ad5ec0e6481dd3c9c24640e444605136ad5ec0ce064fd7c9c24640c6e6994d36ad5ec0f3864556c8c246405b75c2f036ad5ec09f88ea52c8c24640d2d6d2ed36ad5ec0a61d4828c7c24640c0f8b36936ad5ec0655ccc2ac7c24640f698486936ad5ec0236d3e09c7c24640
  bbox:
  - -122.7065321
  - 45.5216991
  - -122.7063582
  - 45.5218896
  index_anchor_offset_m: 2.92
---

# 91000814 — Greenwood, Frederick and Grace, House

248 SW. Kingston Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `dcf5e535-0c21-43e1-b855-c9b8f7804724`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000814.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000814 — Greenwood, Frederick and Grace, House, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st Arts&Crafts shingle+stucco steep intersecting hipped-gable roof,large clinker brick chimney W front,bays 3 elevations dormers 2,asymmetrical plan,photo S/E
Model: eave 6.4 m, total 10.6 m; GERS dcf5e535-0c21-43e1-b855-c9b8f7804724; Overture footprint area 206 m2, queue height 5.5188727378845215, floors 2, match score 80.0. Bespoke features in script: chimneys(b,1,TOTAL+0.6);dormers_front(b,FRONT,2,EAVE,TOTAL);bay_front(b,FRONT,2,EAVE,0.68,2.8)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/91000814.py; models/oregon/by-gers/dcf5e535-0c21-43e1-b855-c9b8f7804724/model.gltf; models/oregon/by-gers/dcf5e535-0c21-43e1-b855-c9b8f7804724/metadata.json; render1; render2; 91000814-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: roof steepened (TOTAL 10.6->12.2), walls darkened to shingle tone, clinker chimney enlarged to landmark scale. Script pipeline/manual/91000814.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
