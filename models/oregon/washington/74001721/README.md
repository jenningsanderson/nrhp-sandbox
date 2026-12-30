---
nrhp_ref: '74001721'
nrhp_refs_all:
- '74001721'
name: Smith, Alvin T., House
state: oregon
county: Washington
county_slug: washington
city: Forest Grove
address: S. Elm St.
gers_id: 96dadb84-cdb1-48ab-8fa5-0b4d1aa8a908
status: finished
publishable: true
held_reason: null
lon: -123.1040796111111
lat: 45.50442088888889
eave_height_m: 6.8
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001721.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001721.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001721
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/74001721.py
model_file: models/oregon/washington/models-by-gers/96dadb84-cdb1-48ab-8fa5-0b4d1aa8a908.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -123.1040796111111
  lat: 45.50442088888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000001b30a3b3a7c65ec063015d4590c04640a4a08092a7c65ec06d8901b793c0464067d883a4aac65ec08b2ce3f093c04640de67a6c5aac65ec0c265ba7c90c0464067203b14aac65ec0756c4e6f90c0464056fa6420aac65ec0e00ed4298fc04640fde2ad4ea9c65ec06996ba1a8fc046400f098442a9c65ec0bc32b96290c046401b30a3b3a7c65ec063015d4590c04640
  bbox:
  - -123.1041731
  - 45.5043672
  - -123.1039778
  - 45.5045148
  index_anchor_offset_m: 4.19
---

# 74001721 — Smith, Alvin T., House

S. Elm St., Forest Grove, Washington County, Oregon.

Status **finished**. GERS `96dadb84-cdb1-48ab-8fa5-0b4d1aa8a908`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001721.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001721 — Smith, Alvin T., House, Forest Grove**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Alvin Smith c1850s Classical Revival 2.5st rectangular side-hall gable-end facade E,clapboard corner pilasters,broad frieze deep cornice eave returns,1st hip extension S/W,brick foundation,6/6 sash,photo E gable facade + 1st wing
Model: eave 6.8 m, total 9.1 m, 2 modelled floor(s), gable roof; GERS 96dadb84-cdb1-48ab-8fa5-0b4d1aa8a908; Overture footprint area 189 m2, queue height 9.1, floors 2, match score 95.0. Bespoke features in script: pediment_front(b,FRONT,6.8,8.9,0.92,0.4); chimneys(b,1,TOTAL-0.4)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/74001721.py; models/oregon/by-gers/96dadb84-cdb1-48ab-8fa5-0b4d1aa8a908/model.gltf; models/oregon/by-gers/96dadb84-cdb1-48ab-8fa5-0b4d1aa8a908/metadata.json; render1; render2; 74001721-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: pediment narrowed to gable-end facade, tall chimney per E photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
