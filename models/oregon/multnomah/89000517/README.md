---
nrhp_ref: '89000517'
nrhp_refs_all:
- '89000517'
name: Shogren, Fred A., May, and Ann, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 400 NE. 62nd Ave.
gers_id: b22f0e7d-f4af-44d0-9f00-ec835355c130
status: finished
publishable: true
held_reason: null
lon: -122.59907505555556
lat: 45.52582762777777
eave_height_m: 7.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000517.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000517.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000517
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
source_script: pipeline/manual/89000517.py
model_file: models/oregon/multnomah/models-by-gers/b22f0e7d-f4af-44d0-9f00-ec835355c130.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.59907505555556
  lat: 45.52582762777777
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000012000000999aa9b555a65ec00d85741d4fc34640f29df3ae55a65ec00d6bcfd14fc34640987d683057a65ec09c25b7dc4fc3464062ddd33057a65ec054a703594fc346403e74e6c358a65ec0a8a55e5c4fc3464008d451c458a65ec08a027d224fc3464014515d0a59a65ec072929c024fc3464020e5716259a65ec0f0575c774ec34640ea44dd6259a65ec09da1b8e34dc346404490decb58a65ec06704c01d4dc34640d94fb5cc58a65ec0fd5305fe4bc34640f23e332d56a65ec0749e0ce94bc346404b427d2656a65ec0ea86b7184dc34640d45636bd55a65ec056c7e0174dc346402d5a80b655a65ec01f80d4264ec34640a445c71f56a65ec0b43fab274ec34640fe48111956a65ec0a2444b1e4fc34640999aa9b555a65ec00d85741d4fc34640
  bbox:
  - -122.5992057
  - 45.5257541
  - -122.5989797
  - 45.5258747
  index_anchor_offset_m: 2.86
---

# 89000517 — Shogren, Fred A., May, and Ann, House

400 NE. 62nd Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `b22f0e7d-f4af-44d0-9f00-ec835355c130`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000517.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000517 — Shogren, Fred A., May, and Ann, House, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2.5st shingle Arts&Crafts English cottage,S pergola porch stone piers diamond panes,2st apsidal W turret conical roof massive stone chimney,gable dormer,photo frontal
Model: eave 7.0 m, total 10.8 m; GERS b22f0e7d-f4af-44d0-9f00-ec835355c130; Overture footprint area 180 m2, queue height 9.9, floors 2, match score 79.8. Bespoke features in script: porch_front(b,FRONT,0.62,2.0,3.4,4);tower_corner(b,FRONT,-1,3.0,7.2,2.8,octagon=True);dormers_front(b,FRONT,1,EAVE,TOTAL);chimneys(b,1,TOTAL+0.6)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/89000517.py; models/oregon/by-gers/b22f0e7d-f4af-44d0-9f00-ec835355c130/model.gltf; models/oregon/by-gers/b22f0e7d-f4af-44d0-9f00-ec835355c130/metadata.json; render1; render2; 89000517-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: apsidal turret enlarged/taller with conical cap, pergola porch widened, stone chimney raised (turret was hidden token). Script pipeline/manual/89000517.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
