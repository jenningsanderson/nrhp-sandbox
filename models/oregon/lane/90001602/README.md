---
nrhp_ref: '90001602'
nrhp_refs_all:
- '90001602'
name: Wilson, Woodrow, Junior High School
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 650 W. Twelfth Ave.
gers_id: 32ce56fd-bc6d-41af-87a8-73d822a46a15
status: finished
publishable: true
held_reason: null
lon: -123.10264244594596
lat: 44.04624273243243
eave_height_m: 9
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001602.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001602.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001602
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
source_script: pipeline/manual/90001602.py
model_file: models/oregon/lane/models-by-gers/32ce56fd-bc6d-41af-87a8-73d822a46a15.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.10264244594596
  lat: 44.04624273243243
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000025000000381a1b1593c65ec0e9a683abf20546406baba3f496c65ec0d164b5aff2054640cbcae5f596c65ec03ec5bb6df0054640242a543797c65ec03ec5bb6df0054640ee89bf3797c65ec03ef90505ef054640e20cb4f196c65ec0a9392f04ef054640a14b38f496c65ec0fbf48e09e70546400ce8853b97c65ec0fbf48e09e7054640d647f13b97c65ec0676902a0e505464095415a0897c65ec0676902a0e50546402a01310997c65ec06256de44e3054640084ec7ad93c65ec0cd960744e3054640084ec7ad93c65ec0f771d98de30546403ec3e5c292c65ec0f771d98de3054640082351c392c65ec0df77c201e3054640f217699890c65ec04ab8eb00e305464027b8fd9790c65ec0c7ed3c96e3054640631b02918fc65ec0322e6695e3054640631b02918fc65ec00f869565e3054640b2f2cb608cc65ec050471163e30546401d33f55f8cc65ec096ed9e97e5054640d6f95c128cc65ec096ed9e97e50546400c9af1118cc65ec0efeab01de70546403575c35b8cc65ec084aa871ee70546401717fd578cc65ec0ebcc98ddee054640e8363c188cc65ec0ebcc98ddee054640537765178cc65ec0eac6606af005464059d878558cc65ec0eac6606af0054640fab836548cc65ec0316dee9ef20546404ba8853790c65ec0192b20a3f20546404ba8853790c65ec0bf83faf1f2054640aac42bff90c65ec05443d1f2f2054640df64c0fe90c65ec036583849f30546405c806c4892c65ec0cb170f4af305464026e0d74892c65ec06c859feef20546406dbaaf1493c65ec0014576eff2054640381a1b1593c65ec0e9a683abf2054640
  bbox:
  - -123.1029806
  - 44.0459901
  - -123.1022992
  - 44.0464871
  index_anchor_offset_m: 1.0
---

# 90001602 — Wilson, Woodrow, Junior High School

650 W. Twelfth Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `32ce56fd-bc6d-41af-87a8-73d822a46a15`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001602.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001602 — Wilson, Woodrow, Junior High School (Eugene, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1924 2st stucco/concrete junior high, square plan, flat roof, full entablature, rounded-pediment parapets, expansive windows between pilaster strips, arched N entry portico; photos viewed

Model: Overture footprint/GERS `32ce56fd-bc6d-41af-87a8-73d822a46a15` roots shape/orientation/size; eave 9 m, total 10.2 m; model bbox approx 54.9 x 55.4 m plan, 10.2 m high. Packet `models/oregon/by-gers/32ce56fd-bc6d-41af-87a8-73d822a46a15/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/90001602.py`, render1, render2, `models/oregon/by-gers/32ce56fd-bc6d-41af-87a8-73d822a46a15/model.gltf`, `models/oregon/by-gers/32ce56fd-bc6d-41af-87a8-73d822a46a15/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: arched N entry portico added (was pediment only), columns flanking. Regenerated bespoke script (no procedural generator), render3 saved: render3.
