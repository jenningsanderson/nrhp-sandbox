---
nrhp_ref: 07000924
nrhp_refs_all:
- 07000924
name: English Settlement School
state: oregon
county: Douglas
county_slug: douglas
city: Oakland
address: 17455 Elkhead Rd.
gers_id: ddbb93ae-ece6-4f87-b59f-63036da987bf
status: finished
publishable: true
held_reason: null
lon: -123.22405724000001
lat: 43.47213256
eave_height_m: 3.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000924.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000924.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000924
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
source_script: pipeline/manual/07000924.py
model_file: models/oregon/douglas/models-by-gers/ddbb93ae-ece6-4f87-b59f-63036da987bf.gltf
index: models/oregon/douglas/index.yaml
anchor:
  lon: -123.22405724000001
  lat: 43.47213256
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000006f6017ea55ce5ec0d95e0b7a6fbc45404add843158ce5ec09d88d92670bc454079d44e8358ce5ec04baa5be26dbc45409e57e13b56ce5ec087808d356dbc45406f6017ea55ce5ec0d95e0b7a6fbc4540
  bbox:
  - -123.2241524
  - 43.4720828
  - -123.2239938
  - 43.4721726
  index_anchor_offset_m: 1.39
---

# 07000924 — English Settlement School

17455 Elkhead Rd., Oakland, Douglas County, Oregon.

Status **finished**. GERS `ddbb93ae-ece6-4f87-b59f-63036da987bf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000924.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**07000924 — English Settlement School, Oakland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 1st balloon-frame rectangular school,front-gabled E entrance,shiplap,3 tall 4/4 windows N+S,fieldstone step,metal/shingle gable roof,photo N/W+S
Model: eave 3.8 m, total 6.4 m; GERS ddbb93ae-ece6-4f87-b59f-63036da987bf; Overture footprint area 90 m2, queue height 2.9462532997131348, floors None, match score 67.9. Bespoke script pipeline/manual/07000924.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/07000924.py; models/oregon/by-gers/ddbb93ae-ece6-4f87-b59f-63036da987bf/model.gltf; models/oregon/by-gers/ddbb93ae-ece6-4f87-b59f-63036da987bf/metadata.json; render1; render2; 07000924-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: front gable steepened (TOTAL 6.4->7.6) and tall 4/4 window band added per N/W photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
