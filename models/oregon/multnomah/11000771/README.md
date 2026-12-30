---
nrhp_ref: '11000771'
nrhp_refs_all:
- '11000771'
name: Springdale School
state: oregon
county: Multnomah
county_slug: multnomah
city: Corbett
address: 32405 E. Historic Columbia R. Hwy.
gers_id: 64715551-c89e-407e-a9ed-a46e4f87c624
status: finished
publishable: true
held_reason: null
lon: -122.32966556363637
lat: 45.51934216363637
eave_height_m: 4.5
total_height_m: 7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000771.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000771.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000771
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/11000771.py
model_file: models/oregon/multnomah/models-by-gers/64715551-c89e-407e-a9ed-a46e4f87c624.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.32966556363637
  lat: 45.51934216363637
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000004e95946016955ec0937f773c77c24640180c097316955ec0723447567ec24640696e85b01a955ec0f5b63e517ec24640d5aeaeaf1a955ec037da160a7dc24640816500031c955ec00d5b69087dc24640c2267c001c955ec063adeb6179c246408c101e6d1c955ec0ceed146179c246406391706b1c955ec076f63a4e76c2464078b81d1a16955ec0b2b2c75576c246400d78f41a16955ec0bdfe243e77c246404e95946016955ec0937f773c77c24640
  bbox:
  - -122.32986
  - 45.5192354
  - -122.329474
  - 45.5194805
  index_anchor_offset_m: 4.74
---

# 11000771 — Springdale School

32405 E. Historic Columbia R. Hwy., Corbett, Multnomah County, Oregon.

Status **finished**. GERS `64715551-c89e-407e-a9ed-a46e4f87c624`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000771.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Separate Photos PDF not digitized; embedded Text photos viewed
- Unseen elevations inferred plain from footprint; secondary bay rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**11000771 — Springdale School (Corbett, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1931 Springdale School 1st Art Deco facing S, symmetrical stucco facade, projecting hip-roof entrance tall pilasters recessed doors, 6/6 sash, auditorium gambrel + later E/W additions in footprint, brick chimney; photos embedded in Text viewed

Model: Overture footprint/GERS `64715551-c89e-407e-a9ed-a46e4f87c624` roots shape/orientation/size; eave 4.5 m, total 7 m; model bbox approx 30.6 x 29.0 m plan, 7.6 m high. Packet `models/oregon/by-gers/64715551-c89e-407e-a9ed-a46e4f87c624/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Separate Photos PDF not digitized; embedded Text photos viewed; Unseen elevations inferred plain from footprint; secondary bay rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/11000771.py`, render1, render2, `models/oregon/by-gers/64715551-c89e-407e-a9ed-a46e4f87c624/model.gltf`, `models/oregon/by-gers/64715551-c89e-407e-a9ed-a46e4f87c624/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and embedded nomination photos in Text PDF viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: projecting entrance pediment + pilaster columns added, parapet crests increased. Regenerated bespoke script (no procedural generator), render3 saved: render3.
