---
nrhp_ref: 01000931
nrhp_refs_all:
- 01000931
name: First Presbyterian Church of Redmond
state: oregon
county: Deschutes
county_slug: deschutes
city: Redmond
address: 641 SE Cascade Ave.
gers_id: 94fb7087-9ada-4d1e-995f-2fc5f9af671a
status: finished
publishable: true
held_reason: null
lon: -121.17509774
lat: 44.2747915
eave_height_m: 5.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000931.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000931.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000931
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
source_script: pipeline/manual/01000931.py
model_file: models/oregon/deschutes/models-by-gers/94fb7087-9ada-4d1e-995f-2fc5f9af671a.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.17509774
  lat: 44.2747915
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000c27751aa334b5ec0d0c1e9132f234640a9e4f791364b5ec05949d0042f23464008ed3081364b5ec015e3fc4d28234640ecdff599334b5ec0f79b3f5c28234640c27751aa334b5ec0d0c1e9132f234640
  bbox:
  - -121.1752057
  - 44.2746675
  - -121.1750245
  - 44.2748742
  index_anchor_offset_m: 2.67
---

# 01000931 — First Presbyterian Church of Redmond

641 SE Cascade Ave., Redmond, Deschutes County, Oregon.

Status **finished**. GERS `94fb7087-9ada-4d1e-995f-2fc5f9af671a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01000931.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**01000931 — First Presbyterian Church of Redmond, Redmond**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 1st Gothic Revival/Queen Anne 40x72ft clapboard+shingle bands multi-gable,2st SW steeple steep bell-cast hip belfry,Gothic arch windows,octagonal E chancel bay,photo S/W facades
Model: eave 5.2 m, total 11.0 m; GERS 94fb7087-9ada-4d1e-995f-2fc5f9af671a; Overture footprint area 322 m2, queue height 4.853155612945557, floors None, match score 55.0. Bespoke features in script: tower_corner(b,FRONT,-1,3.6,10.0,3.6,octagon=False);band(b,0,0.9,'stone',0.08)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/01000931.py; models/oregon/by-gers/94fb7087-9ada-4d1e-995f-2fc5f9af671a/model.gltf; models/oregon/by-gers/94fb7087-9ada-4d1e-995f-2fc5f9af671a/metadata.json; render1; render2; 01000931-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: steeple tower raised/narrowed so bell-cast spire clears sanctuary roof (was floating tip behind roof); front gable pediment added. Script pipeline/manual/01000931.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
