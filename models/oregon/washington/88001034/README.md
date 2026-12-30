---
nrhp_ref: '88001034'
nrhp_refs_all:
- '88001034'
name: Cornelius, Benjamin, Jr., House
state: oregon
county: Washington
county_slug: washington
city: Forest Grove
address: 2314 Nineteenth Ave.
gers_id: 2e9c2db5-6831-4da3-8fef-45e698e7f423
status: finished
publishable: true
held_reason: null
lon: -123.10590749999999
lat: 45.51800491428571
eave_height_m: 6.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001034.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001034.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001034
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/88001034.py
model_file: models/oregon/washington/models-by-gers/2e9c2db5-6831-4da3-8fef-45e698e7f423.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -123.10590749999999
  lat: 45.51800491428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000047776bf4c5c65ec0d9ab34ce4bc24640a796adf5c5c65ec0b9dc05ef50c246405ec4d21bc9c65ec08f5d58ed50c24640c904fc1ac9c65ec0086c184f4ec246407682a21ec7c65ec09c2bef4f4ec24640e2c2cb1dc7c65ec044ec5dcd4bc2464047776bf4c5c65ec0d9ab34ce4bc24640
  bbox:
  - -123.1060247
  - 45.5179383
  - -123.1058322
  - 45.5180949
  index_anchor_offset_m: 5.75
---

# 88001034 — Cornelius, Benjamin, Jr., House

2314 Nineteenth Ave., Forest Grove, Washington County, Oregon.

Status **finished**. GERS `2e9c2db5-6831-4da3-8fef-45e698e7f423`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001034.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001034 — Cornelius, Benjamin, Jr., House (Forest Grove)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/88001034-Text.pdf`, `88001034-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: c1873 Italianate/Gothic 2st rectangle + 1st L appendages, steep gable, veranda square columns entablature upper deck balustrade, polygonal bay ogee arches, hooded lintels; photo veranda/bay

Model: bespoke `pipeline/manual/88001034.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 180 m2, GERS `2e9c2db5-6831-4da3-8fef-45e698e7f423`).
Eave 6.6 m, total 9.6 m, roof `gable`, floors/opening rows 2.
Features written in script: porch, bay, balcony, chim.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was front-edge/render-azimuth choice hiding the principal facade features
(and, where applicable, roof/feature placement noted in script comments).
Render2 after fix: render azimuth corrected to principal front elevation,
feature placement corrected where render1 put it on a long side.
Renders: render1, render2.

Gaps: Secondary elevations/additions simplified to footprint walls + principal
roof mass; fine ornament (brackets, cresting, patterned shingles/brick,
signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/88001034.py`; packet `models/oregon/by-gers/2e9c2db5-6831-4da3-8fef-45e698e7f423/model.gltf` +
`metadata.json` (125304 bytes, sha256 83e38da50b0a…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/88001034-Text.pdf`), nomination photos viewed (`88001034-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: floating balcony slabs hid veranda/bay; balconies reduced to upper deck over veranda, bay enlarged, porch deepened. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
