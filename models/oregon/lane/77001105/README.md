---
nrhp_ref: '77001105'
nrhp_refs_all:
- '77001105'
name: Palace Hotel
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 488 Willamette St.
gers_id: 45866905-37ff-40ab-b090-e882a1cda71d
status: finished
publishable: true
held_reason: null
lon: -123.09300754
lat: 44.05455532
eave_height_m: 10
total_height_m: 13
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001105.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001105.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001105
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
source_script: pipeline/manual/77001105.py
model_file: models/oregon/lane/models-by-gers/45866905-37ff-40ab-b090-e882a1cda71d.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09300754
  lat: 44.05455532
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 010300000001000000050000007e24dbaff1c55ec090920d5afe064640a5773b0cf7c55ec078503f5efe06464064b6bf0ef7c55ec075abe7a4f706464007c3cab2f1c55ec08dedb5a0f70646407e24dbaff1c55ec090920d5afe064640
  bbox:
  - -123.0932042
  - 44.054432
  - -123.0928764
  - 44.0546377
  index_anchor_offset_m: 3.47
---

# 77001105 — Palace Hotel

488 Willamette St., Eugene, Lane County, Oregon.

Status **finished**. GERS `45866905-37ff-40ab-b090-e882a1cda71d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001105.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**77001105 — Palace Hotel (Eugene, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1903 3st frame Palace Hotel, rectangular+W wings in footprint, hip roof bracketed eaves, veranda roof/columns wrapping S/E/N (balustrade removed 1929-34), 1/1 sash shiplap; photos viewed

Model: Overture footprint/GERS `45866905-37ff-40ab-b090-e882a1cda71d` roots shape/orientation/size; eave 10 m, total 13 m; model bbox approx 29.1 x 23.1 m plan, 13.0 m high. Packet `models/oregon/by-gers/45866905-37ff-40ab-b090-e882a1cda71d/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/77001105.py`, render1, render2, `models/oregon/by-gers/45866905-37ff-40ab-b090-e882a1cda71d/model.gltf`, `models/oregon/by-gers/45866905-37ff-40ab-b090-e882a1cda71d/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: central 2nd-level balcony + bracketed eave band + vertical sign added per photo (veranda retained). Regenerated bespoke script (no procedural generator), render3 saved: render3.
