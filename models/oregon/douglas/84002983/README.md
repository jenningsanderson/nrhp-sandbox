---
nrhp_ref: '84002983'
nrhp_refs_all:
- '84002983'
name: Canyonville Methodist Church
state: oregon
county: Douglas
county_slug: douglas
city: Canyonville
address: 2nd and Pine Sts.
gers_id: e03e2390-6227-409b-9073-31663cce84e6
status: finished
publishable: true
held_reason: null
lon: -123.28027421333333
lat: 42.92711984666666
eave_height_m: 4.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002983.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002983.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002983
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
source_script: pipeline/manual/84002983.py
model_file: models/oregon/douglas/models-by-gers/e03e2390-6227-409b-9073-31663cce84e6.gltf
index: models/oregon/douglas/index.yaml
anchor:
  lon: -123.28027421333333
  lat: 42.92711984666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000486aa164f2d15ec0736c98fcaa764540071feffaf1d15ec062bf27d6a976454043b00518f1d15ec04f68a384aa7645405b3a8b83f0d15ec086f766e5a87645404b372e88edd15ec05553ed2eab76454033688de6edd15ec02b8c88bdab7645408ce1a073edd15ec037209d15ac7645409270c6d5edd15ec0e996c228ad764540bc90b355eed15ec078c773c7ac764540fd964a89eed15ec0787fbc57ad764540bb7372d0efd15ec0a2bcea5cac764540ccc4beaef0d15ec0714683caae76454019a1e936f2d15ec04e5c339ead76454079dad083f1d15ec0379666a9ab764540486aa164f2d15ec0736c98fcaa764540
  bbox:
  - -123.2804195
  - 42.9270293
  - -123.2801179
  - 42.9272092
  index_anchor_offset_m: 1.86
---

# 84002983 — Canyonville Methodist Church

2nd and Pine Sts., Canyonville, Douglas County, Oregon.

Status **finished**. GERS `e03e2390-6227-409b-9073-31663cce84e6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002983.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84002983 — Canyonville Methodist Church, Canyonville**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 1st Classic Revival frame church 25x50ft,gable roof clapboard,E front,bell tower/steeple in photo,added wings in footprint,photo front
Model: eave 4.4 m, total 7.8 m; GERS e03e2390-6227-409b-9073-31663cce84e6; Overture footprint area 254 m2, queue height 5.921149253845215, floors None, match score 60.1. Bespoke script pipeline/manual/84002983.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/84002983.py; models/oregon/by-gers/e03e2390-6227-409b-9073-31663cce84e6/model.gltf; models/oregon/by-gers/e03e2390-6227-409b-9073-31663cce84e6/metadata.json; render1; render2; 84002983-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: square louvered belfry tower with low hip cap enlarged behind front gable and porch gable strengthened per front photo/Sec7; TOTAL 7.8->9.4. Regenerated bespoke script (no procedural generator), render3 saved: render3.
