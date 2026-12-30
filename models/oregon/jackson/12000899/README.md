---
nrhp_ref: '12000899'
nrhp_refs_all:
- '12000899'
name: Washington Elementary School
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 610 S. Peach St.
gers_id: 2a25cb5d-40a7-48c1-ba53-c48fee2b2230
status: finished
publishable: true
held_reason: null
lon: -122.88353013478262
lat: 42.31696920869565
eave_height_m: 9
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000899.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000899.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000899
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/12000899.py
model_file: models/oregon/jackson/models-by-gers/2a25cb5d-40a7-48c1-ba53-c48fee2b2230.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.88353013478262
  lat: 42.31696920869565
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000170000001cc81fb182b85ec06ad37da598284540b9fa56908bb85ec011d033ac98284540ee9aeb8f8bb85ec020e1c50c9e284540e686f0798fb85ec01adcd6169e284540da65097c8fb85ec08151932a9b2845408661760591b85ec0abd0402c9b284540a4bf3c0991b85ec0a20c553195284540756c4e6f90b85ec0258f4c2c9528454092ca147390b85ec0a3d00da8922845400502f8028eb85ec0b50dedad922845408268f7f58db85ec0204e16ad92284540ee0d19ea8bb85ec050d2b2a492284540004bf8ef8bb85ec010ef94698f28454052e45afe8db85ec08d6c9d6e8f28454046c373008eb85ec09f0bd92f8e28454029de12ca8cb85ec00b4c022f8e284540be9de9ca8cb85ec07ed1d4a189284540305c678d8bb85ec09613a39d89284540711de38a8bb85ec09613a39d89284540a92ee06586b85ec00154cc9c892845400f53115d86b85ec0ef586c938a284540bdbfe6c182b85ec0485cb68c8a2845401cc81fb182b85ec06ad37da598284540
  bbox:
  - -122.8838523
  - 42.3166996
  - -122.8829768
  - 42.3173245
  index_anchor_offset_m: 12.04
---

# 12000899 — Washington Elementary School

610 S. Peach St., Medford, Jackson County, Oregon.

Status **finished**. GERS `2a25cb5d-40a7-48c1-ba53-c48fee2b2230`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000899.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Separate Photos PDF not digitized; embedded Text photos viewed
- Unseen elevations inferred plain from footprint; secondary bay rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**12000899 — Washington Elementary School (Medford, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1931 2st Stripped Classical school, asymmetrical U footprint, flat roof/continuous parapet, smooth stucco, symmetrical E fenestration, two formal E entrances, longer N wing with additions; photos embedded in Text viewed

Model: Overture footprint/GERS `2a25cb5d-40a7-48c1-ba53-c48fee2b2230` roots shape/orientation/size; eave 9 m, total 10.2 m; model bbox approx 73.8 x 69.5 m plan, 9.7 m high. Packet `models/oregon/by-gers/2a25cb5d-40a7-48c1-ba53-c48fee2b2230/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Separate Photos PDF not digitized; embedded Text photos viewed; Unseen elevations inferred plain from footprint; secondary bay rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/12000899.py`, render1, render2, `models/oregon/by-gers/2a25cb5d-40a7-48c1-ba53-c48fee2b2230/model.gltf`, `models/oregon/by-gers/2a25cb5d-40a7-48c1-ba53-c48fee2b2230/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and embedded nomination photos in Text PDF viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: two formal E entrances given arched surrounds + parapet crests per embedded photos. Regenerated bespoke script (no procedural generator), render3 saved: render3.
