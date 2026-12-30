---
nrhp_ref: '81000354'
nrhp_refs_all:
- '81000354'
name: Anderson School
state: montana
county: Gallatin
county_slug: gallatin
city: Gallatin Gateway
address: E of Gallatin Gateway
gers_id: 58e92662-6380-4c26-a3e4-d6da41c49941
status: finished
publishable: true
held_reason: null
lon: -111.10466632
lat: 45.59809096
eave_height_m: 3.45
total_height_m: 7.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000354.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000354.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000354
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Independent review recorded in judge_summary but no verdict or rubric scores; sculpting package verdict UNJUDGED (no JUDGE.md). Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: 'None major: near-square footprint matches square hip-roofed type; east entry porch
    and south 4-window wall align with photo viewpoint.'
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/81000354.py
model_file: models/montana/gallatin/models-by-gers/58e92662-6380-4c26-a3e4-d6da41c49941.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.10466632
  lat: 45.59809096
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000e76d11bdb1c65bc0bd1e4c8a8fcc4640cdc3ae92b4c65bc09fa97c748fcc4640dfe98486b4c65bc0befca94c8ccc46402e347cb0b1c65bc0713150638ccc4640e76d11bdb1c65bc0bd1e4c8a8fcc4640
  bbox:
  - -111.1047713
  - 45.5980316
  - -111.1045953
  - 45.5981305
  index_anchor_offset_m: 14.67
---

# 81000354 — Anderson School

E of Gallatin Gateway, Gallatin Gateway, Gallatin County, Montana.

Status **finished**. GERS `58e92662-6380-4c26-a3e4-d6da41c49941`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000354.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

None major: near-square footprint matches square hip-roofed type; east entry porch and south 4-window wall align with photo viewpoint.

## Gaps

- Contributing frame stable west of school excluded: matched building only
- North elevation undocumented, fenestration inferred; bungalow-style eave brackets omitted
- Siding colour inferred from dark tone in B/W photo

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000354 Anderson School — manual review**

Sources: nomination Text (read, S7/description) + Photo p.1 (from SE) (viewed). Script `pipeline/manual/81000354.py`; renders render1, render2.

Render1: hip fan roof flat/warped, chimney floated above slope. Render2 (az35, SE): planar hip, east dormer + entry porch, south 4 small square windows, chimney seated. Remaining: north fenestration inferred, stable excluded, siding colour from B/W tone.

Note: shared render() is a painter's-sort preview; occasional triangle interleaving (window trim, sign panels) is a preview artifact, glTF geometry is depth-tested in viewers. Gaps/footprintMismatch/heights recorded in model metadata.json.

### Independent review 2026-12-24 — verdict: fixed

Render3 (az35, SE) vs Photo p.1 + text. Largest: south windows evenly spaced vs grouped band of 4 + 1 square; east entry 3 openings vs door flanked by large+small each side; dormer window tiny/buried; porch posts/roof illegible. Fixed all + narrower chimney. Remaining: north fenestration inferred, stable excluded, siding colour from B/W. Eave 3.45/total 7.05m glTF-verified.
