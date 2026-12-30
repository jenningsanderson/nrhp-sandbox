---
nrhp_ref: '99000950'
nrhp_refs_all:
- '99000950'
name: Oregon Short Line Railroad Depot
state: oregon
county: Malheur
county_slug: malheur
city: Ontario
address: 300 Depot Lane
gers_id: 8f8756a5-8f81-486c-9bd8-4bd1ad015ced
status: finished
publishable: true
held_reason: null
lon: -116.96218045384616
lat: 44.023696723076924
eave_height_m: 5.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000950.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000950.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000950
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
source_script: pipeline/manual/99000950.py
model_file: models/oregon/malheur/models-by-gers/8f8756a5-8f81-486c-9bd8-4bd1ad015ced.gltf
index: models/oregon/malheur/index.yaml
anchor:
  lon: -116.96218045384616
  lat: 44.023696723076924
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000079623145943d5dc0c2734a9b05034640c0cc77f0933d5dc01452c8df0703464091909268933d5dc0cc1594580803464067e3d242933d5dc090f7aa95090346407377e79a933d5dc090aff3250a03464085419946933d5dc0facf3f660c034640d2206008943d5dc0ac32f8a00c034640fc9f0d0a943d5dc088b839950c0346401954c0e2953d5dc04db4f51d0d034640478d0931973d5dc0346376bb03034640254a31f6943d5dc040b50b17030346409c381499943d5dc0c7a64bb50503464079623145943d5dc0c2734a9b05034640
  bbox:
  - -116.962353
  - 44.0235318
  - -116.9621131
  - 44.0238378
  index_anchor_offset_m: 3.95
---

# 99000950 — Oregon Short Line Railroad Depot

300 Depot Lane, Ontario, Malheur County, Oregon.

Status **finished**. GERS `8f8756a5-8f81-486c-9bd8-4bd1ad015ced`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000950.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000950 — Oregon Short Line Railroad Depot, Ontario**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 1.5-2st concrete-block-as-stone depot 98x36ft,red brick trim,Richardsonian/Craftsman,flared hip roof wide bracketed eaves,7 dormers,arched W entry,E pentagonal track bay,photo W/E/end
Model: eave 5.0 m, total 8.6 m; GERS 8f8756a5-8f81-486c-9bd8-4bd1ad015ced; Overture footprint area 418 m2, queue height None, floors None, match score 73.2. Bespoke script pipeline/manual/99000950.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/99000950.py; models/oregon/by-gers/8f8756a5-8f81-486c-9bd8-4bd1ad015ced/model.gltf; models/oregon/by-gers/8f8756a5-8f81-486c-9bd8-4bd1ad015ced/metadata.json; render1; render2; 99000950-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: dormers increased 3->7 and wide bracketed eave band + track-side bay added per W/E photos/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
