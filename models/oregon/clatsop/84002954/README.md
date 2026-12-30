---
nrhp_ref: '84002954'
nrhp_refs_all:
- '84002954'
name: Clatsop County Courthouse
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 749 Commerical St.
gers_id: 52b9eff4-c7bf-4014-9412-5148630d6212
status: finished
publishable: true
held_reason: null
lon: -123.83250674000001
lat: 46.18810604
eave_height_m: 16.5
total_height_m: 18.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002954.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002954.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002954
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
source_script: pipeline/manual/84002954.py
model_file: models/oregon/clatsop/models-by-gers/52b9eff4-c7bf-4014-9412-5148630d6212.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.83250674000001
  lat: 46.18810604
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000f2ae1f074af55ec0f24817f60f1847402a64f89944f55ec063601dc70f1847403657cd7344f55ec0ffebdcb4191847409966bad749f55ec0f91400e319184740f2ae1f074af55ec0f24817f60f184740
  bbox:
  - -123.8326433
  - 46.1879815
  - -123.832303
  - 46.18829
  index_anchor_offset_m: 4.21
---

# 84002954 — Clatsop County Courthouse

749 Commerical St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `52b9eff4-c7bf-4014-9412-5148630d6212`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002954.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84002954 — Clatsop County Courthouse, Astoria**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 3st Tenino stone/pressed brick courthouse 120x94ft,roofline ~60ft,terra-cotta trim,raised ground floor wide stairs N/S,shallow dome removed 1949 (not modelled),photo aerial/front
Model: eave 16.5 m, total 18.3 m; GERS 52b9eff4-c7bf-4014-9412-5148630d6212; Overture footprint area 858 m2, queue height None, floors 1, match score 55.0. Bespoke script pipeline/manual/84002954.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/84002954.py; models/oregon/by-gers/52b9eff4-c7bf-4014-9412-5148630d6212/model.gltf; models/oregon/by-gers/52b9eff4-c7bf-4014-9412-5148630d6212/metadata.json; render1; render2; 84002954-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: wide entrance stairs/portico and terra-cotta cornice band added per aerial/front photos/Sec7 (roofline 60ft, dome removed 1949 not modelled). Regenerated bespoke script (no procedural generator), render3 saved: render3.
