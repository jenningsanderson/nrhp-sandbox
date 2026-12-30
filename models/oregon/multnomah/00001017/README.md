---
nrhp_ref: '00001017'
nrhp_refs_all:
- '00001017'
name: First Regiment Armory Annex
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 123 NW Eleventh Ave.
gers_id: 9f8a39a9-5c74-469e-885b-01e0e5a47ea6
status: finished
publishable: true
held_reason: null
lon: -122.68159276000002
lat: 45.52420946
eave_height_m: 11
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001017.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001017.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001017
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
source_script: pipeline/manual/00001017.py
model_file: models/oregon/multnomah/models-by-gers/9f8a39a9-5c74-469e-885b-01e0e5a47ea6.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68159276000002
  lat: 45.52420946
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000004c8688409aab5ec0861f9c4f1dc346409f9e2dd6a6ab5ec0b61902db1cc3464004954ca9a6ab5ec0bbe12d4613c34640b17ca7139aab5ec0f627f1b913c346404c8688409aab5ec0861f9c4f1dc34640
  bbox:
  - -122.6820579
  - 45.5240257
  - -122.6812791
  - 45.524332
  index_anchor_offset_m: 6.81
---

# 00001017 — First Regiment Armory Annex

123 NW Eleventh Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `9f8a39a9-5c74-469e-885b-01e0e5a47ea6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001017.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**00001017 — First Regiment Armory Annex, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: 2st Castellated 1891 random ashlar stone+brick,pentagonal corner tower,central recessed arched entrance flanked turrets crenellated parapets loopholes,E+W entrances,photo E elevation stone base brick upper narrow arched slots
Model: eave 11 m, total 12.4 m, 2 modelled floor(s), flat roof; GERS 9f8a39a9-5c74-469e-885b-01e0e5a47ea6; Overture footprint area 1950 m2, queue height 12.0, floors 3, match score 95.0. Bespoke features in script: tower_corner(b,FRONT,1,4.2,13.2,0.6); tower_corner(b,FRONT,-1,3.4,12.6,0.6); crenellate(b,FRONT,11.6,16); band(b,0,4.2,'stone',0.14)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/00001017.py; models/oregon/by-gers/9f8a39a9-5c74-469e-885b-01e0e5a47ea6/model.gltf; models/oregon/by-gers/9f8a39a9-5c74-469e-885b-01e0e5a47ea6/metadata.json; render1; render2; 00001017-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: taller castellated turrets and deeper stone base band per E elevation photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
