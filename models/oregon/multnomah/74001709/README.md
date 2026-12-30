---
nrhp_ref: '74001709'
nrhp_refs_all:
- '74001709'
name: Pittock Mansion
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3229 NW Pittock Dr.
gers_id: 915870f3-0af2-485c-a546-e94f34b1efc6
status: finished
publishable: true
held_reason: null
lon: -122.7162395
lat: 45.5251956
eave_height_m: 11
total_height_m: 17
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001709.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001709.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001709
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
source_script: pipeline/manual/74001709.py
model_file: models/oregon/multnomah/models-by-gers/915870f3-0af2-485c-a546-e94f34b1efc6.gltf
index: models/oregon/multnomah/index.yaml
---

# 74001709 — Pittock Mansion

3229 NW Pittock Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `915870f3-0af2-485c-a546-e94f34b1efc6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001709.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001709 — Pittock Mansion (Portland, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: Pittock Mansion French Renaissance/Chateauesque, cut gray sandstone, steep hip roofs, NE front, two turrets with conical roofs, dormers steep hips, centered chimney, columned 1st element; gate lodge/garage excluded; photos/elevation viewed

Model: Overture footprint/GERS `915870f3-0af2-485c-a546-e94f34b1efc6` roots shape/orientation/size; eave 11 m, total 17 m; model bbox approx 31.1 x 35.7 m plan, 17.0 m high. Packet `models/oregon/by-gers/915870f3-0af2-485c-a546-e94f34b1efc6/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/74001709.py`, render1, render2, `models/oregon/by-gers/915870f3-0af2-485c-a546-e94f34b1efc6/model.gltf`, `models/oregon/by-gers/915870f3-0af2-485c-a546-e94f34b1efc6/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: conical turrets enlarged/raised, steep dormers added per NE photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
