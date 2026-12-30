---
nrhp_ref: '73001581'
nrhp_refs_all:
- '73001581'
name: Port, Dr. Luke A., House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 1116 Mission St., SE
gers_id: bd5ba9ac-2c3d-49c0-948d-e4a441a7fc41
status: finished
publishable: true
held_reason: null
lon: -123.03177877142856
lat: 44.92993220714286
eave_height_m: 8
total_height_m: 15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001581.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001581.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001581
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
source_script: pipeline/manual/73001581.py
model_file: models/oregon/marion/models-by-gers/bd5ba9ac-2c3d-49c0-948d-e4a441a7fc41.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.03177877142856
  lat: 44.92993220714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000e0000005bb9725108c25ec00199e7d2097746405b5ab2cf08c25ec0ad94545c0b774640baa46abb09c25ec072207fc40a7746403d86223809c25ec04facf82b097746406cabfead09c25ec061ef0fa5077746407ee8ddb309c25ec04466d3b60677464001de02090ac25ec039903f62057746407357659508c25ec0276d05a8047746407f4a3a6f08c25ec0f7a0b1400577464073b6251708c25ec0bcb61215057746401483763d07c25ec0cc43a67c08774640c10e52a607c25ec0d8a9a8b0087746405ba5057907c25ec0010fb166097746405bb9725108c25ec00199e7d209774640
  bbox:
  - -123.0318625
  - 44.9298296
  - -123.0316919
  - 44.9300342
  index_anchor_offset_m: 1.04
---

# 73001581 — Port, Dr. Luke A., House

1116 Mission St., SE, Salem, Marion County, Oregon.

Status **finished**. GERS `bd5ba9ac-2c3d-49c0-948d-e4a441a7fc41`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/73001581.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**73001581 — Port, Dr. Luke A., House (Salem, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1894 Queen Anne Deepwood 2st+observatory, clapboard/shingle strata, complex gable/hip roofs, square bell-cast steeple tower, veranda/porte-cochere, dressed-stone S chimney with round-arch stained glass; photos viewed

Model: Overture footprint/GERS `bd5ba9ac-2c3d-49c0-948d-e4a441a7fc41` roots shape/orientation/size; eave 8 m, total 15 m; model bbox approx 15.8 x 23.2 m plan, 15.0 m high. Packet `models/oregon/by-gers/bd5ba9ac-2c3d-49c0-948d-e4a441a7fc41/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/73001581.py`, render1, render2, `models/oregon/by-gers/bd5ba9ac-2c3d-49c0-948d-e4a441a7fc41/model.gltf`, `models/oregon/by-gers/bd5ba9ac-2c3d-49c0-948d-e4a441a7fc41/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: bell-cast observatory tower enlarged, veranda widened, dressed-stone chimney added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
