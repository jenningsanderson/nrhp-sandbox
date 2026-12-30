---
nrhp_ref: '90001586'
nrhp_refs_all:
- '90001586'
name: Black, A. H. and Company, Building
state: oregon
county: Coos
county_slug: coos
city: Myrtle Point
address: 531 Spruce St.
gers_id: 728076b7-1a4d-422c-ba77-b20942e75151
status: finished
publishable: true
held_reason: null
lon: -124.14108614285715
lat: 43.065108300000006
eave_height_m: 8.5
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001586.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001586.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001586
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
source_script: pipeline/manual/90001586.py
model_file: models/oregon/coos/models-by-gers/728076b7-1a4d-422c-ba77-b20942e75151.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.14108614285715
  lat: 43.065108300000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000002750c42206095fc00300112c5888454085dcfb0a08095fc03e46d49f58884540cc15945808095fc0695b28f455884540f6f065a208095fc07c2eae4c538845404f22c2bf08095fc00674154152884540bbf5f5d706095fc05fed28ce518845402750c42206095fc00300112c58884540
  bbox:
  - -124.141159
  - 43.0649965
  - -124.1409995
  - 43.0652046
  index_anchor_offset_m: 2.85
---

# 90001586 — Black, A. H. and Company, Building

531 Spruce St., Myrtle Point, Coos County, Oregon.

Status **finished**. GERS `728076b7-1a4d-422c-ba77-b20942e75151`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001586.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001586 — Black, A. H. and Company, Building, Myrtle Point**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st Italianate brick 34x60ft 28ft tall box,flattened-W rolled roof,S display windows central recessed entry,upper stucco pilasters cornice 3 arched 1/1 hood molds,photo S/NW
Model: eave 8.5 m, total 9.2 m; GERS 728076b7-1a4d-422c-ba77-b20942e75151; Overture footprint area 210 m2, queue height None, floors None, match score 79.6. Bespoke features in script: awning_front(b,FRONT,3.8,0.88,1.3);crests(b,FRONT,EAVE,4);band(b,4.4,4.65,'trim',0.1)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/90001586.py; models/oregon/by-gers/728076b7-1a4d-422c-ba77-b20942e75151/model.gltf; models/oregon/by-gers/728076b7-1a4d-422c-ba77-b20942e75151/metadata.json; render1; render2; 90001586-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: stuccoed upper storey band over brick ground floor added (render all-brick); non-historic awning removed, shopfront spacing widened. Script pipeline/manual/90001586.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
