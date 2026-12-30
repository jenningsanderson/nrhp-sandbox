---
nrhp_ref: '78002327'
nrhp_refs_all:
- '78002327'
name: Jenkins, Belle Ainsworth, Estate
state: oregon
county: Washington
county_slug: washington
city: Beaverton
address: 20950 SW Farmington Rd.
gers_id: 5c31d441-41a8-4fa3-9f22-deb54a75beae
status: finished
publishable: true
held_reason: null
lon: -122.8914305125
lat: 45.460872012500005
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002327.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002327.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002327
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/78002327.py
model_file: models/oregon/washington/models-by-gers/5c31d441-41a8-4fa3-9f22-deb54a75beae.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.8914305125
  lat: 45.460872012500005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000008000000a5c5747c0fb95ec0c88965e9f9ba4640b2930bdf0cb95ec01be4e434faba46404165fcfb0cb95ec09713fe56fcba4640b8f41e1d0db95ec07e834078feba46404e4d38aa09b95ec04251eadcfeba464078280af409b95ec099ccc2e803bb464069c1300510b95ec081a4993803bb4640a5c5747c0fb95ec0c88965e9f9ba4640
  bbox:
  - -122.8916028
  - 45.4607517
  - -122.8912149
  - 45.4610568
  index_anchor_offset_m: 10.89
---

# 78002327 — Jenkins, Belle Ainsworth, Estate

20950 SW Farmington Rd., Beaverton, Washington County, Oregon.

Status **finished**. GERS `5c31d441-41a8-4fa3-9f22-deb54a75beae`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002327.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002327 — Jenkins, Belle Ainsworth, Estate (Beaverton, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1912 L-plan 1.5st main house (estate), dark-brown wide lap siding, pitched roofs/shed dormers, 12ft covered porch across N facade on peeled-log columns, casements; photos viewed

Model: Overture footprint/GERS `5c31d441-41a8-4fa3-9f22-deb54a75beae` roots shape/orientation/size; eave 4.2 m, total 7.5 m; model bbox approx 30.8 x 38.9 m plan, 7.5 m high. Packet `models/oregon/by-gers/5c31d441-41a8-4fa3-9f22-deb54a75beae/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/78002327.py`, render1, render2, `models/oregon/by-gers/5c31d441-41a8-4fa3-9f22-deb54a75beae/model.gltf`, `models/oregon/by-gers/5c31d441-41a8-4fa3-9f22-deb54a75beae/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: roof lowered (TOTAL 7.5->6.8), taller casements, five shed dormers per photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
