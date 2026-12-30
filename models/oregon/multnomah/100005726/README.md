---
nrhp_ref: '100005726'
nrhp_refs_all:
- '100005726'
name: Postal Employees Credit Union
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 421 SE 10th Ave.
gers_id: 5f0eb0c8-8859-4337-a9fd-add878e1fcc4
status: finished
publishable: true
held_reason: null
lon: -122.65596731176471
lat: 45.51955182941177
eave_height_m: 6.3
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005726.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005726.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005726
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read
    from cache; substitute source viewed; render2 compared against photo/text. independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100005726.py
model_file: models/oregon/multnomah/models-by-gers/5f0eb0c8-8859-4337-a9fd-add878e1fcc4.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65596731176471
  lat: 45.51955182941177
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000110000000a7f2b7ef8a95ec08d63247b84c2464072906b9efea95ec01b1e0c8684c24640666f84a0fea95ec0abf8d04f82c246404fd42d96fda95ec08279234e82c246400d13b298fda95ec08f47bab07fc24640d8721d99fda95ec04ea0e3fe7ec24640ef0d74a3fea95ec0781f91007fc24640198d21a5fea95ec055f3c1d77cc246409f550b91f8a95ec05bf8b0cd7cc2464075d65d8ff8a95ec00cdf67017fc24640ec7c89c2f8a95ec0a19e3e027fc24640624b8fa6faa95ec060ddc2047fc24640cd8bb8a5faa95ec012cab1ab7fc2464038cce1a4faa95ec0dc54939680c24640d9ac9fa3faa95ec0b730c15f82c2464033fed87ff8a95ec06432665c82c246400a7f2b7ef8a95ec08d63247b84c24640
  bbox:
  - -122.6561673
  - 45.5194337
  - -122.6557918
  - 45.5196693
  index_anchor_offset_m: 4.41
---

# 100005726 — Postal Employees Credit Union

421 SE 10th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `5f0eb0c8-8859-4337-a9fd-add878e1fcc4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005726.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- SUBSTITUTE source labelled; nomination not digitized at NPS

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; substitute source viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100005726 — Postal Employees Credit Union, Portland**

Verdict: publishable
Source: SUBSTITUTE source labelled (nomination not digitized at NPS); substitute description/photo read and viewed
Evidence: SUBSTITUTE NPS PDFs not digitized, Oregon SHPO record: 1962 1st International/NW Regional H-plan on concrete pilotis parking below,vertical wood siding stucco scalloped aluminum screens,flat roof parapet,wave-roof light monitor colored glazing
Model: eave 6.3 m, total 7.6 m; GERS 5f0eb0c8-8859-4337-a9fd-add878e1fcc4; Overture footprint area 587 m2, queue height 6.3, floors None, match score 79.9. Bespoke features in script: columns_front(b,FRONT,6,2.8,1.2,0.85);b.box('accent',b.cx,b.cy,EAVE,EAVE+1.1,7.0,4.0)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Substitute source, not nomination-photo reviewed. Separate reviewer follows.
Files: pipeline/manual/100005726.py; models/oregon/by-gers/5f0eb0c8-8859-4337-a9fd-add878e1fcc4/model.gltf; models/oregon/by-gers/5f0eb0c8-8859-4337-a9fd-add878e1fcc4/metadata.json; render1; render2; 100005726-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; substitute source viewed; render2 compared against photo/text.
Largest discrepancy fix: substitute SHPO evidence: pilotis level expressed as recessed dark glass band with denser columns (was solid walls to ground); wave monitor enlarged in glass. Script pipeline/manual/100005726.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
