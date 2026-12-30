---
nrhp_ref: '82001501'
nrhp_refs_all:
- '82001501'
name: Cox-Williams House
state: oregon
county: Columbia
county_slug: columbia
city: St. Helens
address: 280 S. 1st St.
gers_id: 7b7185ad-cbe8-4913-9380-3907d6a02ae8
status: finished
publishable: true
held_reason: null
lon: -122.79749237142858
lat: 45.862608814285714
eave_height_m: 7
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001501.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001501.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001501
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/82001501.py
model_file: models/oregon/columbia/models-by-gers/7b7185ad-cbe8-4913-9380-3907d6a02ae8.gltf
index: models/oregon/columbia/index.yaml
anchor:
  lon: -122.79749237142858
  lat: 45.862608814285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000025d126e208b35ec0401c7ffd6bee4640c415061b0db35ec01775f74a6aee46404dce9a690cb35ec0132054f366ee46405afbf14d09b35ec02a00c63368ee46404e4d38aa09b35ec0e26135f169ee4640a2db018d08b35ec088e821646aee464025d126e208b35ec0401c7ffd6bee4640
  bbox:
  - -122.7976749
  - 45.8625168
  - -122.7973969
  - 45.8626706
  index_anchor_offset_m: 5.82
---

# 82001501 — Cox-Williams House

280 S. 1st St., St. Helens, Columbia County, Oregon.

Status **finished**. GERS `7b7185ad-cbe8-4913-9380-3907d6a02ae8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82001501.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82001501 — Cox-Williams House (St. Helens, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 2st Italianate frame house, low hip roof, W front, 6ft verandah wrapping W/S/E with turned columns, shiplap, 1/1 sash with shutters, rear kitchen wing in footprint; photos viewed

Model: Overture footprint/GERS `7b7185ad-cbe8-4913-9380-3907d6a02ae8` roots shape/orientation/size; eave 7 m, total 10.5 m; model bbox approx 23.7 x 17.6 m plan, 10.5 m high. Packet `models/oregon/by-gers/7b7185ad-cbe8-4913-9380-3907d6a02ae8/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/82001501.py`, render1, render2, `models/oregon/by-gers/7b7185ad-cbe8-4913-9380-3907d6a02ae8/model.gltf`, `models/oregon/by-gers/7b7185ad-cbe8-4913-9380-3907d6a02ae8/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: hip lowered (TOTAL 10.5->9.4), verandah deepened to 2.7m, spurious bay removed, bracketed eave band. Regenerated bespoke script (no procedural generator), render3 saved: render3.
