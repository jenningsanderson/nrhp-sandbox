---
nrhp_ref: '96000170'
nrhp_refs_all:
- '96000170'
name: Oregon Power Company's Springfield Substation
state: oregon
county: Lane
county_slug: lane
city: Springfield
address: 590 Main St.
gers_id: 4c5bc90c-f183-41dc-9dd0-39c9af17021e
status: finished
publishable: true
held_reason: null
lon: -123.01852903076923
lat: 44.04641255384615
eave_height_m: 9
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000170.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000170.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000170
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
source_script: pipeline/manual/96000170.py
model_file: models/oregon/lane/models-by-gers/4c5bc90c-f183-41dc-9dd0-39c9af17021e.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.01852903076923
  lat: 44.04641255384615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000035423f532fc15ec05a626534f2054640db4fc6f830c15ec05a626534f20546407c3084f730c15ec0e48d27ddf1054640283229f430c15ec003571e49ee054640948cf73e30c15ec0c295a24bee054640ca2c8c3e30c15ec0572d9f9bec054640e78a524230c15ec0e02a4f20ec0546407d6a06022ec15ec0e02a4f20ec054640368d92fc2dc15ec0775b3343f4054640ee224c512ec15ec0a1dae044f4054640f49a68a12ec15ec0369ab745f405464059a5f44c2fc15ec0f4d83b48f405464035423f532fc15ec05a626534f2054640
  bbox:
  - -123.018614
  - 44.0462685
  - -123.0184318
  - 44.0465174
  index_anchor_offset_m: 2.63
---

# 96000170 — Oregon Power Company's Springfield Substation

590 Main St., Springfield, Lane County, Oregon.

Status **finished**. GERS `4c5bc90c-f183-41dc-9dd0-39c9af17021e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000170.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000170 — Oregon Power Company's Springfield Substation (Springfield, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1911 Oregon Power substation 2st brick Chicago/Commercial, corner Main/6th, tall upper sash, stone trim/belt, parapet cornice, ground storefronts awnings, lower S annex in footprint; photos viewed

Model: Overture footprint/GERS `4c5bc90c-f183-41dc-9dd0-39c9af17021e` roots shape/orientation/size; eave 9 m, total 10.5 m; model bbox approx 16.2 x 27.9 m plan, 9.4 m high. Packet `models/oregon/by-gers/4c5bc90c-f183-41dc-9dd0-39c9af17021e/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/96000170.py`, render1, render2, `models/oregon/by-gers/4c5bc90c-f183-41dc-9dd0-39c9af17021e/model.gltf`, `models/oregon/by-gers/4c5bc90c-f183-41dc-9dd0-39c9af17021e/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: stepped parapet crests, awnings deepened, belt course added (1st front vs 2st rear read). Regenerated bespoke script (no procedural generator), render3 saved: render3.
