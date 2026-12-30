---
nrhp_ref: '73002338'
nrhp_refs_all:
- '73002338'
name: Cape Arago Lighthouse
state: oregon
county: Coos
county_slug: coos
city: Charleston
address: Gregory Point, N of Cape Arago and about 2 mi. SW of Coos Bay entrance
gers_id: e0e85c78-0a95-4950-8c8a-24c2f824427a
status: finished
publishable: true
held_reason: null
lon: -124.3752645
lat: 43.341262719999996
eave_height_m: 4.2
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73002338.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73002338.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73002338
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
source_script: pipeline/manual/73002338.py
model_file: models/oregon/coos/models-by-gers/e0e85c78-0a95-4950-8c8a-24c2f824427a.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.3752645
  lat: 43.341262719999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000465b3a8b03185fc0be535cb0afab45407491e79f05185fc017299485afab4540031ebd8605185fc0ae50ffb4acab4540ec29de6d03185fc0e93a9ee0acab4540465b3a8b03185fc0be535cb0afab4540
  bbox:
  - -124.3753433
  - 43.3412081
  - -124.3752093
  - 43.3412991
  index_anchor_offset_m: 1.4
---

# 73002338 — Cape Arago Lighthouse

Gregory Point, N of Cape Arago and about 2 mi. SW of Coos Bay entrance, Charleston, Coos County, Oregon.

Status **finished**. GERS `e0e85c78-0a95-4950-8c8a-24c2f824427a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/73002338.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**73002338 — Cape Arago Lighthouse, Charleston**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: octagonal tower integrated into 1st workroom,hip roof W dormer,beltcourse,4 tower windows S,gallery+lantern,photo distant island/station
Model: eave 4.2 m, total 14.5 m; GERS e0e85c78-0a95-4950-8c8a-24c2f824427a; Overture footprint area 99 m2, queue height 13.0, floors None, match score 62.7. Bespoke script pipeline/manual/73002338.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/73002338.py; models/oregon/by-gers/e0e85c78-0a95-4950-8c8a-24c2f824427a/model.gltf; models/oregon/by-gers/e0e85c78-0a95-4950-8c8a-24c2f824427a/metadata.json; render1; render2; 73002338-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: gallery/beltcourse ring and tower window band added per station photo/Sec7 (octagonal tower in workroom). Regenerated bespoke script (no procedural generator), render3 saved: render3.
