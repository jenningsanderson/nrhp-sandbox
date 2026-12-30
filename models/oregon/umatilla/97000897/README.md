---
nrhp_ref: '97000897'
nrhp_refs_all:
- '97000897'
name: Arlington Hotel
state: oregon
county: Umatilla
county_slug: umatilla
city: Echo
address: 131 W. Main St.
gers_id: 8a2b7418-cb13-41d5-962e-2a23a4447f6e
status: finished
publishable: true
held_reason: null
lon: -119.19649411428573
lat: 45.74253838571428
eave_height_m: 7
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000897.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000897.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000897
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
source_script: pipeline/manual/97000897.py
model_file: models/oregon/umatilla/models-by-gers/8a2b7418-cb13-41d5-962e-2a23a4447f6e.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -119.19649411428573
  lat: 45.74253838571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000afee586c93cc5dc0d6cb4aee0bdf46409675a49f95cc5dc07795ffda0bdf4640e95cf69095cc5dc031adf2a908df464003c875f890cc5dc04318e4d308df4640eb9cb00e91cc5dc04c6c3eae0ddf4640eaaae57393cc5dc02ff76e980ddf4640afee586c93cc5dc0d6cb4aee0bdf4640
  bbox:
  - -119.1966323
  - 45.7424519
  - -119.1963483
  - 45.742605
  index_anchor_offset_m: 3.91
---

# 97000897 — Arlington Hotel

131 W. Main St., Echo, Umatilla County, Oregon.

Status **finished**. GERS `8a2b7418-cb13-41d5-962e-2a23a4447f6e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000897.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000897 — Arlington Hotel (Echo, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: c1882 2.5st Arlington Hotel 28x66ft, gable roof, shiplap/board-batten additions in L footprint, recessed corner entrance, 4/4+1/1 sash projecting cornices, brick chimney; photos viewed

Model: Overture footprint/GERS `8a2b7418-cb13-41d5-962e-2a23a4447f6e` roots shape/orientation/size; eave 7 m, total 10.5 m; model bbox approx 22.7 x 18.7 m plan, 10.5 m high. Packet `models/oregon/by-gers/8a2b7418-cb13-41d5-962e-2a23a4447f6e/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/97000897.py`, render1, render2, `models/oregon/by-gers/8a2b7418-cb13-41d5-962e-2a23a4447f6e/model.gltf`, `models/oregon/by-gers/8a2b7418-cb13-41d5-962e-2a23a4447f6e/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: gable steepened (TOTAL 10.5->11.6), wide frieze band, corner entrance porch widened. Regenerated bespoke script (no procedural generator), render3 saved: render3.
