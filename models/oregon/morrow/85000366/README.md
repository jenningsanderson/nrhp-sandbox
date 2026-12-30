---
nrhp_ref: '85000366'
nrhp_refs_all:
- '85000366'
name: Morrow County Courthouse
state: oregon
county: Morrow
county_slug: morrow
city: Heppner
address: 100 Court St.
gers_id: 8afeddac-8689-4608-bac0-5c2753a1b23c
status: finished
publishable: true
held_reason: null
lon: -119.55024424000001
lat: 45.35349591
eave_height_m: 9.5
total_height_m: 21.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000366.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000366.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000366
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
source_script: pipeline/manual/85000366.py
model_file: models/oregon/morrow/models-by-gers/8afeddac-8689-4608-bac0-5c2753a1b23c.gltf
index: models/oregon/morrow/index.yaml
anchor:
  lon: -119.55024424000001
  lat: 45.35349591
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a000000d896a6ad36e35dc020d9b7ee41ad464083ff081e3ae35dc0321697f441ad4640361da6223ae35dc0f823fbd63dad4640bfbb95253ae35dc0416c9f443aad46403dbbd7a436e35dc0c4ee963f3aad464055fda5a036e35dc0746db9443fad4640c218912834e35dc08caf87403fad4640ce39782634e35dc0449b2d6a41ad4640a3f611ae36e35dc09799886d41ad4640d896a6ad36e35dc020d9b7ee41ad4640
  bbox:
  - -119.550424
  - 45.3533401
  - -119.550058
  - 45.3535753
  index_anchor_offset_m: 6.26
---

# 85000366 — Morrow County Courthouse

100 Court St., Heppner, Morrow County, Oregon.

Status **finished**. GERS `8afeddac-8689-4608-bac0-5c2753a1b23c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000366.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85000366 — Morrow County Courthouse, Heppner**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st dark basalt courthouse 82x51ft,light sandstone trim/quoins,hip roof,W entrance pavilion,domed clock cupola 71ft total,5 bays,1st NE annex in footprint
Model: eave 9.5 m, total 21.6 m; GERS 8afeddac-8689-4608-bac0-5c2753a1b23c; Overture footprint area 523 m2, queue height 7.629604816436768, floors None, match score 71.5. Bespoke script pipeline/manual/85000366.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/85000366.py; models/oregon/by-gers/8afeddac-8689-4608-bac0-5c2753a1b23c/model.gltf; models/oregon/by-gers/8afeddac-8689-4608-bac0-5c2753a1b23c/metadata.json; render1; render2; 85000366-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: domed clock cupola narrowed with clock band and entrance pavilion pediment strengthened per elevation/Sec7 (71ft total). Regenerated bespoke script (no procedural generator), render3 saved: render3.
