---
nrhp_ref: '92000090'
nrhp_refs_all:
- '92000090'
name: Nichols, Dr. A. S., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1961 SW. Vista Ave.
gers_id: bbd35a97-d9d0-41dc-b4cd-7f1abde3b119
status: finished
publishable: true
held_reason: null
lon: -122.69751001818182
lat: 45.512997454545456
eave_height_m: 7.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000090.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000090.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000090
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
source_script: pipeline/manual/92000090.py
model_file: models/oregon/multnomah/models-by-gers/bbd35a97-d9d0-41dc-b4cd-7f1abde3b119.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69751001818182
  lat: 45.512997454545456
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000f4ab94f9a2ac5ec06a183e22a6c14640b3c23e4ba1ac5ec049b9a063acc1464083c2a04ca3ac5ec08fef9c77adc14640e859ff9da3ac5ec0bad0a634acc146402f6585c7a3ac5ec06c054d4bacc146400b8c063aa4ac5ec03854e7acaac14640521e2796a5ac5ec0c6f4296cabc146405204824aa6ac5ec0b67b03dda8c146401d9837e2a4ac5ec0921bea1ca8c146402e1a321ea5ac5ec01c8f6335a7c14640f4ab94f9a2ac5ec06a183e22a6c14640
  bbox:
  - -122.6976496
  - 45.5128825
  - -122.6973446
  - 45.5131063
  index_anchor_offset_m: 0.44
---

# 92000090 — Nichols, Dr. A. S., House

1961 SW. Vista Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `bbd35a97-d9d0-41dc-b4cd-7f1abde3b119`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000090.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92000090 — Nichols, Dr. A. S., House, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2.5st Colonial Revival weatherboard shallow hipped roof widows walk,elaborate classical ornament,2st gabled portico,1/1 sash shutters,Palladian dormer,photo E/S
Model: eave 7.4 m, total 10.6 m; GERS bbd35a97-d9d0-41dc-b4cd-7f1abde3b119; Overture footprint area 312 m2, queue height 9.5, floors 3, match score 79.9. Bespoke features in script: columns_front(b,FRONT,4,6.8,2.0,0.42);pediment_front(b,FRONT,EAVE,TOTAL,0.44,0.6);dormers_front(b,FRONT,1,EAVE,TOTAL);chimneys(b,2,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/92000090.py; models/oregon/by-gers/bbd35a97-d9d0-41dc-b4cd-7f1abde3b119/model.gltf; models/oregon/by-gers/bbd35a97-d9d0-41dc-b4cd-7f1abde3b119/metadata.json; render1; render2; 92000090-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: widow's-walk balustrade crests and cornice band added; 2st portico columns widened/deepened. Script pipeline/manual/92000090.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
