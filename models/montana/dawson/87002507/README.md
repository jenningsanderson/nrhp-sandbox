---
nrhp_ref: '87002507'
nrhp_refs_all:
- '87002507'
name: Northern Pacific Railroad Settling Tanks
state: montana
county: Dawson
county_slug: dawson
city: Glendive
address: Towne and Clough Sts.
gers_id: a4fe4fc0-2678-47f9-9ab1-54b688682d27
status: finished
publishable: true
held_reason: null
lon: -104.71782195714286
lat: 47.10682702857143
eave_height_m: 5.3
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002507.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002507.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002507
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Independent review recorded in judge_summary but no verdict or rubric scores; sculpting package verdict UNJUDGED (no JUDGE.md). Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: 'MAJOR: Overture polygon is a 15.0x26.7m irregular blob, not the circular/semicircular
    tanks; it extends ~4.5m north beyond the semicircular tank (yard/residence merged). Evidence form
    sculpted to centroid/south extent; do not trust polygon edges.'
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87002507.py
model_file: models/montana/dawson/models-by-gers/a4fe4fc0-2678-47f9-9ab1-54b688682d27.gltf
index: models/montana/dawson/index.yaml
anchor:
  lon: -104.71782195714286
  lat: 47.10682702857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000070000006e4cf49eef2d5ac088b02b77b08d4740a8cefe9bf22d5ac00bd7fe29b08d47400176244df22d5ac0fc3b365daa8d47400dc51d6ff22d5ac0d9999da0a88d47406e4cf49eef2d5ac062218491a88d4740200e6d5bef2d5ac055f7c8e6aa8d47406e4cf49eef2d5ac088b02b77b08d4740
  bbox:
  - -104.7179327
  - 47.1067068
  - -104.7177342
  - 47.1069478
  index_anchor_offset_m: 11.69
---

# 87002507 — Northern Pacific Railroad Settling Tanks

Towne and Clough Sts., Glendive, Dawson County, Montana.

Status **finished**. GERS `a4fe4fc0-2678-47f9-9ab1-54b688682d27`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002507.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

MAJOR: Overture polygon is a 15.0x26.7m irregular blob, not the circular/semicircular tanks; it extends ~4.5m north beyond the semicircular tank (yard/residence merged). Evidence form sculpted to centroid/south extent; do not trust polygon edges.

## Gaps

- Caretaker/pumper residence NE (Photo p.5) excluded: matched complex only
- Tank diameters/positions estimated (no plan dimensions in text); wall height 10ft and semicircular north tank are from text
- Asphalt-sheet vs vertical-board siding distinction simplified; post-and-beam structure not shown

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87002507 Northern Pacific Settling Tanks — manual review**

Sources: nomination Text (read, S7/description) + Photos pp.1,3 (east, SW tank) (viewed). Script `pipeline/manual/87002507.py`; renders render1, render2.

Render1: centre block blank east face, tank dormer oversized. Render2: two conical-roof round tanks (concrete lower/board upper) joined by 2-story gable centre + west shed, overhead doors. Remaining: footprint blob vs circular tanks flagged major; caretaker residence excluded; tank sizes estimated to extent.

Note: shared render() is a painter's-sort preview; occasional triangle interleaving (window trim, sign panels) is a preview artifact, glTF geometry is depth-tested in viewers. Gaps/footprintMismatch/heights recorded in model metadata.json.

### Independent review 2026-12-24 — verdict: fixed/held

Render3 (az35) vs Photos pp.1,3 + text. Largest: tank walls 3.7m vs text 10ft to eaves (6ft concrete + 4ft frame); both tanks full circles vs 'semi-circular and circular'. Fixed walls to 3.05m (concrete 1.83m), north tank semicircular flat side to centre, lower cone apexes. footprintMismatch VERIFIED HONEST: footprint is 15.0x26.7m 6-point blob (x -8.4..6.6, y -13.3..13.4), not circular; extends ~4.5m north beyond semicircular tank, updated in metadata. HELD on tank diameters/positions (no plan dimensions in text, estimated) and shed orientation. Total 7.9m (centre) glTF-verified.
