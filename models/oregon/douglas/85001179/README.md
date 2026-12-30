---
nrhp_ref: '85001179'
nrhp_refs_all:
- '85001179'
name: Methodist Episcopal Church South
state: oregon
county: Douglas
county_slug: douglas
city: Roseburg
address: 809 SE Main St.
gers_id: 1e204a38-1acb-4d7d-a8e5-e8c1748c9b82
status: finished
publishable: true
held_reason: null
lon: -123.34485468
lat: 43.206598559999996
eave_height_m: 6.0
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001179.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001179.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001179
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
source_script: pipeline/manual/85001179.py
model_file: models/oregon/douglas/models-by-gers/1e204a38-1acb-4d7d-a8e5-e8c1748c9b82.gltf
index: models/oregon/douglas/index.yaml
anchor:
  lon: -123.34485468
  lat: 43.206598559999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000003218c85812d65ec0350de59f749a4540e45d3f0e14d65ec09d465a2a6f9a454050a73cba11d65ec09e4c929d6d9a45409f61c50410d65ec0cbd2f313739a45403218c85812d65ec0350de59f749a4540
  bbox:
  - -123.3449741
  - 43.2064702
  - -123.3447277
  - 43.2066841
  index_anchor_offset_m: 2.38
---

# 85001179 — Methodist Episcopal Church South

809 SE Main St., Roseburg, Douglas County, Oregon.

Status **finished**. GERS `1e204a38-1acb-4d7d-a8e5-e8c1748c9b82`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85001179.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85001179 — Methodist Episcopal Church South, Roseburg**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: stucco cast-concrete 20thC Gothic church,corner entry tower (belfry removed 1953, modelled low pinnacled cap),flat buttresses,pointed-arch stained glass hood moulds,photo NW historic with belfry
Model: eave 6.0 m, total 10.5 m; GERS 1e204a38-1acb-4d7d-a8e5-e8c1748c9b82; Overture footprint area 258 m2, queue height 4.834420204162598, floors None, match score 67.6. Bespoke script pipeline/manual/85001179.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/85001179.py; models/oregon/by-gers/1e204a38-1acb-4d7d-a8e5-e8c1748c9b82/model.gltf; models/oregon/by-gers/1e204a38-1acb-4d7d-a8e5-e8c1748c9b82/metadata.json; render1; render2; 85001179-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: corner tower crenellated cap/pinnacles and tall lancet band added per NW historic photo/Sec7 (belfry removed 1953, low cap kept). Regenerated bespoke script (no procedural generator), render3 saved: render3.
