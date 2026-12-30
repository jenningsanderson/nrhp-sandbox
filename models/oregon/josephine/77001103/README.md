---
nrhp_ref: '77001103'
nrhp_refs_all:
- '77001103'
name: Newman United Methodist Church
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 128 NE B St.
gers_id: 5a14a8ad-3b98-4dad-9328-840a035064e8
status: finished
publishable: true
held_reason: null
lon: -123.32440166666667
lat: 42.442959986666665
eave_height_m: 7
total_height_m: 25.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001103.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001103.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001103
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
source_script: pipeline/manual/77001103.py
model_file: models/oregon/josephine/models-by-gers/5a14a8ad-3b98-4dad-9328-840a035064e8.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.32440166666667
  lat: 42.442959986666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000b054bc36c0d45ec0b0c7444ab338454009a0bd9fbfd45ec01aba7e66b53845400dc74ed3c2d45ec0b430557ab738454019fca2a9c3d45ec07adc5ca1b4384540f50b1b0ac4d45ec0d940bad8b438454018f66a36c5d45ec0d3212697b5384540b9a57ad7c5d45ec039ab4f83b3384540b3ce9d05c6d45ec07bb482f0b23845401fa2d11dc4d45ec0408864c8b138454001b73874c4d45ec035e0e297b038454008944db9c2d45ec02966738baf38454067857d96c2d45ec017b3caf1af3845406729594ec2d45ec0c3c8dcc6b038454032022a1cc1d45ec0c4e28112b0384540b054bc36c0d45ec0b0c7444ab3384540
  bbox:
  - -123.3245863
  - 42.4428572
  - -123.3241958
  - 42.4430993
  index_anchor_offset_m: 1.66
---

# 77001103 — Newman United Methodist Church

128 NE B St., Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `5a14a8ad-3b98-4dad-9328-840a035064e8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001103.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**77001103 — Newman United Methodist Church (Grants Pass, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1889 High Victorian Gothic Newman Methodist, modified cruciform wood church, shingled gables, square bell tower octagonal spire cross, hooded lancets, rose windows gable ends, later parlor/Epworth Hall in footprint, 1952 bldg excluded; photo viewed

Model: Overture footprint/GERS `5a14a8ad-3b98-4dad-9328-840a035064e8` roots shape/orientation/size; eave 7 m, total 24 m; model bbox approx 32.7 x 27.4 m plan, 25.2 m high. Packet `models/oregon/by-gers/5a14a8ad-3b98-4dad-9328-840a035064e8/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/77001103.py`, render1, render2, `models/oregon/by-gers/5a14a8ad-3b98-4dad-9328-840a035064e8/model.gltf`, `models/oregon/by-gers/5a14a8ad-3b98-4dad-9328-840a035064e8/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: bell tower/spire widened, rose window enlarged, TOTAL to cross 25.2 per photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
