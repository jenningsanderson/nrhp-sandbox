---
nrhp_ref: '82001514'
nrhp_refs_all:
- '82001514'
name: Swedish Evangelical Mission Covenant Church
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1624 NW Glisan St.
gers_id: cc6cbbdd-c042-44fb-b280-32cce452df7a
status: finished
publishable: true
held_reason: null
lon: -122.68811041818181
lat: 45.5261513
eave_height_m: 12
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001514.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001514.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001514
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
source_script: pipeline/manual/82001514.py
model_file: models/oregon/multnomah/models-by-gers/cc6cbbdd-c042-44fb-b280-32cce452df7a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68811041818181
  lat: 45.5261513
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b00000090fa46cf08ac5ec0888384285fc34640cad875140cac5ec0f3959b035fc34640c47762d60bac5ec0635639fe55c3464054f0cae40aac5ec06f8e290e56c3464018343edd0aac5ec0b0abc95356c346408a93fb1d0aac5ec015e7035d56c3464096b4e21b0aac5ec0158bdf1456c34640370e06e808ac5ec0f843222356c346405b88c4f308ac5ec0bbdd81f057c346402b91faa108ac5ec0a39bb3f457c3464090fa46cf08ac5ec0888384285fc34640
  bbox:
  - -122.6882373
  - 45.5260618
  - -122.6880269
  - 45.5263415
  index_anchor_offset_m: 8.79
---

# 82001514 — Swedish Evangelical Mission Covenant Church

1624 NW Glisan St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `cc6cbbdd-c042-44fb-b280-32cce452df7a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82001514.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82001514 — Swedish Evangelical Mission Covenant Church (Portland, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1912 Swedish Tabernacle 2st brick c50x100ft N-S, symmetrical 3-bay N facade paired doors quadripartite window, battlemented pediment/stepped parapet gable, corner piers, W 5 bays segmental-arch auditorium windows, flat roof; photos viewed

Model: Overture footprint/GERS `cc6cbbdd-c042-44fb-b280-32cce452df7a` roots shape/orientation/size; eave 12 m, total 13.5 m; model bbox approx 16.7 x 31.8 m plan, 14.6 m high. Packet `models/oregon/by-gers/cc6cbbdd-c042-44fb-b280-32cce452df7a/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/82001514.py`, render1, render2, `models/oregon/by-gers/cc6cbbdd-c042-44fb-b280-32cce452df7a/model.gltf`, `models/oregon/by-gers/cc6cbbdd-c042-44fb-b280-32cce452df7a/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: battlemented pediment/crenellation + cross added, auditorium windows made tall 2-level not 3 small floors. Regenerated bespoke script (no procedural generator), render3 saved: render3.
