---
nrhp_ref: '85003236'
nrhp_refs_all:
- '85003236'
name: Eureka Community Hall
state: montana
county: Lincoln
county_slug: lincoln
city: Eureka
address: Cliff St.
gers_id: a1fef2a0-1e05-4b2c-8176-256531cfb43f
status: finished
publishable: true
held_reason: null
lon: -115.05091366666667
lat: 48.87976333333333
eave_height_m: null
total_height_m: 7.120544910430908
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003236.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003236.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003236
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: Rotated notched footprint 26.2x30.6m followed; auditorium+stage+meeting room dims
    (86ft x 62ft) roughly consistent.
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/85003236.py
model_file: models/montana/lincoln/models-by-gers/a1fef2a0-1e05-4b2c-8176-256531cfb43f.gltf
index: models/montana/lincoln/index.yaml
anchor:
  lon: -115.05091366666667
  lat: 48.87976333333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000753fa7203fc35cc07c9a931799704840bbd1c77c40c35cc0967b8159a1704840c6fd47a643c35cc09c6c0377a0704840a227655243c35cc0f6eb4e779e70484024d236fe44c35cc09126de019e7048400daa0d4e44c35cc0c34659bf99704840c05ab56b42c35cc0c90391459a7048409d84d21742c35cc02383dc4598704840753fa7203fc35cc07c9a931799704840
  bbox:
  - -115.051086
  - 48.879647
  - -115.050728
  - 48.879924
  index_anchor_offset_m: 22.96
---

# 85003236 — Eureka Community Hall

Cliff St., Eureka, Lincoln County, Montana.

Status **finished**. GERS `a1fef2a0-1e05-4b2c-8176-256531cfb43f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003236.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Rotated notched footprint 26.2x30.6m followed; auditorium+stage+meeting room dims (86ft x 62ft) roughly consistent.

## Gaps

- Meeting-room side wing merged in footprint; modelled as one mass with clipped-gable roof
- Vertical-log centre wall sections suggested by posts/banding, not individual logs
- Boarded windows shown as dark glass; entrance compass from longest edges, photo captions east/north/south not fully reconciled with rotated footprint

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85003236 Eureka Community Hall — manual review**

Photo viewpoint compared: Looking east/north/south 1983. Nomination Text+Photos PDFs read/viewed 2026-12-24 (cache conflation/batch2/cache/85003236-Text.pdf, 85003236-Photos.pdf).

Iterations: Render1: clipped-gable axis unclear, flat cap. Render2: explicit principal axis, chimney visible, log posts/banding, boarded windows.

Note: shared render() is a painter's-algorithm preview; diagonal wall triangles can cover openings in the PNG that are correctly placed in the glTF (depth-buffered viewers render them fine).

Remaining gaps: Side wing merged in footprint; vertical-log sections suggested not literal; entrance compass not fully reconciled.

### Independent review (render3) — FIXED, pass with gaps
Re-read Section 7 (T-shaped log hall, gently pitched clipped-gable cedar roof, vertical-log centre sections, shingled clipped ends, 3 entrances, boarded windows; stage/auditorium/meeting room), viewed east/north/south photos vs render2. Largest: roof axis ~40deg off footprint long axis and read as flat pyramid, entrance on wrong (long) edge, glass windows instead of boarded, chimney misplaced. Fixed: ridge rebuilt along NNW-SSE main axis offset to main-block centre, clipped-gable end walls, lower meeting-room wing roof, west slope to wing junction, entrances on both gable ends + side, boarded windows, chimney to wing; openings quad fix. Render3 viewed (az55): long log hall, clipped end, boarded windows, verticals. Remaining: wing/main junction simplified, vertical logs suggested, heightM 7.12 rejected as ridge.
