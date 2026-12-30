---
nrhp_ref: '91000748'
nrhp_refs_all:
- '91000748'
name: Lancaster House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 407 Third St.
gers_id: 5e4fff55-4bd5-4e95-b900-f10c4013e5c0
status: finished
publishable: true
held_reason: null
lon: -114.08868765714286
lat: 46.509134442857146
eave_height_m: 3.25
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000748.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000748.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000748
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: Footprint 11.3x13.7m/95m2 L-plan matches text; Overture h4.80 below truncated-pyramid
    ridge 5.9 (ML height likely eave-ish).
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000748.py
model_file: models/montana/ravalli/models-by-gers/5e4fff55-4bd5-4e95-b900-f10c4013e5c0.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.08868765714286
  lat: 46.509134442857146
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000e9263108ac855cc078de7cd92c4147407720fcd5ad855cc0a115736b2d41474024f1f274ae855cc00272d3b0294147407896c569ad855cc0df9bf05c29414740adf13e33ad855cc03238efa42a414740cb52a170ac855cc0c196b2672a414740e9263108ac855cc078de7cd92c414740
  bbox:
  - -114.088773
  - 46.5090748
  - -114.088625
  - 46.5091986
  index_anchor_offset_m: 11.74
---

# 91000748 — Lancaster House

407 Third St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `5e4fff55-4bd5-4e95-b900-f10c4013e5c0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000748.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 11.3x13.7m/95m2 L-plan matches text; Overture h4.80 below truncated-pyramid ridge 5.9 (ML height likely eave-ish).

## Gaps

- Leaded headers/diamond door light not modeled at this scale
- South extension hip intersection with main pyramid simplified (intersecting truncated pyramids)
- Block ashlar texture is flat color

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000748 Lancaster House — manual review**

Sources read/viewed: Text S7 + Photo p1. Nomination text canonical; accepted Overture footprint roots plan/size (see metadata footprintMismatch).

Renders: render1 (iteration 1), render2 (iteration 2, final). Compared render vs nomination photo(s); largest discrepancies fixed:

- Iter1 hip fan read as barn -> iter2 truncated pyramid (flat top) over main mass + south hip extension, steepened/narrowed.

Remaining gaps/inference: Leaded headers not modeled; SE enclosed porch/shed simplified boxes.

Script: pipeline/manual/91000748.py (bespoke; shared _batch2_builder primitives + _finish_st packet writer). No generic generator, no photo textures.

### Independent review (2026-12-24, not sculptor) — fixed

Read nomination text cache + viewed photo pages (pdftoppm; 100002299 substitute Text pp25-26) vs render2, script, metadata. Render3: render3 (viewed vs photo).

Fixed largest discrepancies: Main truncated pyramid was axis-aligned against -12.8deg rotated footprint (corners overhung) - rotated to footprint; south extension was a gable prism, text says hip - now intersecting truncated pyramid. Bowtie openings fixed (shared builder).

Remaining gaps: Leaded headers/diamond door light not modeled; SE enclosed porch/shed simplified; ashlar texture flat.
