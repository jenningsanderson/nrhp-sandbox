---
nrhp_ref: '79002098'
nrhp_refs_all:
- '79002098'
name: St. Paul Roman Catholic Church
state: oregon
county: Marion
county_slug: marion
city: St. Paul
address: Off OR 219
gers_id: a6dd5b42-bcb4-4bb0-b255-320fe7b511c5
status: finished
publishable: true
held_reason: null
lon: -122.97834923846153
lat: 45.21173139615385
eave_height_m: 8
total_height_m: 29.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002098.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002098.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002098
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79002098.py
model_file: models/oregon/marion/models-by-gers/a6dd5b42-bcb4-4bb0-b255-320fe7b511c5.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.97834923846153
  lat: 45.21173139615385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001a000000740d33349ebe5ec0ce5bd0d61c9b4640386513059fbe5ec02112746a1d9b464043cb15399fbe5ec0f7da7dd81c9b464049e47107a0be5ec02112746a1d9b464072497abda0be5ec033970ae01c9b464072eab93ba1be5ec05717015f1b9b4640ba6b09f9a0be5ec02851e56a1a9b4640ea20544ea0be5ec0708d19f2199b46404985b185a0be5ec04c5b1256199b46401ac231cb9ebe5ec071372d1d189b464091966f229fbe5ec00cba7317179b46401b0d85749dbe5ec0ad1397e3159b4640095d78149dbe5ec0dcd9b2d7169b4640103d29939abe5ec054fcdf11159b4640cfc364059abe5ec07d7555a0169b46406afef38f99be5ec0ef5e494d169b46400b9a965899be5ec07dd179e8169b46401171732a99be5ec09bd07f6a179b4640e1760d9f99be5ec09527b5bc179b46409af8591b99be5ec0646fce2d199b4640a46c91b49bbe5ec08d4468041b9b46401628733d9bbe5ec086dd1c531c9b4640684ea8f19cbe5ec07a43d0871d9b46406260c20d9dbe5ec068aacc391d9b4640fd38f5dc9dbe5ec026a199cc1d9b4640740d33349ebe5ec0ce5bd0d61c9b4640
  bbox:
  - -122.9785909
  - 45.2115805
  - -122.9780949
  - 45.2118469
  index_anchor_offset_m: 1.55
---

# 79002098 — St. Paul Roman Catholic Church

Off OR 219, St. Paul, Marion County, Oregon.

Status **finished**. GERS `a6dd5b42-bcb4-4bb0-b255-320fe7b511c5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002098.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002098 — St. Paul Roman Catholic Church (St. Paul, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1846 brick Gothic Revival cruciform church nave 45x100ft transepts, steep gable, pointed-arch openings wood tracery, 1898 SE vestibule/belfry 92ft spire with cross, rose window, buttresses; photos viewed

Model: Overture footprint/GERS `a6dd5b42-bcb4-4bb0-b255-320fe7b511c5` roots shape/orientation/size; eave 8 m, total 28 m; model bbox approx 39.5 x 30.0 m plan, 29.2 m high. Packet `models/oregon/by-gers/a6dd5b42-bcb4-4bb0-b255-320fe7b511c5/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/79002098.py`, render1, render2, `models/oregon/by-gers/a6dd5b42-bcb4-4bb0-b255-320fe7b511c5/model.gltf`, `models/oregon/by-gers/a6dd5b42-bcb4-4bb0-b255-320fe7b511c5/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: rose window arch + entry buttresses added, TOTAL to cross top 29.2 (92ft spire). Regenerated bespoke script (no procedural generator), render3 saved: render3.
