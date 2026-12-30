---
nrhp_ref: '87000698'
nrhp_refs_all:
- '87000698'
name: Ballou & Wright Company Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 327 N.W. Tenth Ave.
gers_id: b2246c17-c762-473b-8c58-dc56393cb4fe
status: finished
publishable: true
held_reason: null
lon: -122.68155726250001
lat: 45.525652275
eave_height_m: 20
total_height_m: 27
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000698.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000698.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000698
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
source_script: pipeline/manual/87000698.py
model_file: models/oregon/multnomah/models-by-gers/b2246c17-c762-473b-8c58-dc56393cb4fe.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68155726250001
  lat: 45.525652275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000008000000781dbb55a1ab5ec06395777a4ac3464066b2c92ba1ab5ec01fbf12a342c34640047866dd9aab5ec00dde57e542c34640ec4ca1f39aab5ec0ff09890f47c346402820370d9bab5ec0c16966d24bc34640e466b8019fab5ec0b0fe74a84bc346408a5a9a5ba1ab5ec03f8b4a8f4bc34640781dbb55a1ab5ec06395777a4ac34640
  bbox:
  - -122.6817235
  - 45.5254711
  - -122.6813272
  - 45.5257514
  index_anchor_offset_m: 2.43
---

# 87000698 — Ballou & Wright Company Building

327 N.W. Tenth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `b2246c17-c762-473b-8c58-dc56393cb4fe`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000698.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000698 — Ballou & Wright Company Building (Portland, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1921 5st reinforced-concrete warehouse 100x100ft, sand-gray brick E/N, strip pilasters, cast-stone string courses/parapet escutcheons, flat roof, elevator tower at NW; 1st S annex excluded from footprint; photos viewed

Model: Overture footprint/GERS `b2246c17-c762-473b-8c58-dc56393cb4fe` roots shape/orientation/size; eave 20 m, total 21.5 m; model bbox approx 31.2 x 31.8 m plan, 26.0 m high. Packet `models/oregon/by-gers/b2246c17-c762-473b-8c58-dc56393cb4fe/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/87000698.py`, render1, render2, `models/oregon/by-gers/b2246c17-c762-473b-8c58-dc56393cb4fe/model.gltf`, `models/oregon/by-gers/b2246c17-c762-473b-8c58-dc56393cb4fe/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: industrial sash enlarged (spacing/w/win_h up), NW elevator tower raised to TOTAL 27. Regenerated bespoke script (no procedural generator), render3 saved: render3.
