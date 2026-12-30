---
nrhp_ref: '77000819'
nrhp_refs_all:
- '77000819'
name: Child, W. C., Ranch
state: montana
county: Jefferson
county_slug: jefferson
city: East Helena
address: S of East Helena on SR 518
gers_id: ac67d3c9-d6ca-46a4-b1e6-2682474693b3
status: finished
publishable: true
held_reason: null
lon: -111.9126299
lat: 46.56813724285714
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000819.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000819.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000819
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: 'SEVERE for ranch as a whole, good for shed: L-strip footprint 70m+21m legs matches
    text 230ft north + 70ft east stone walls. Parent should not present this as the octagonal house.'
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/77000819.py
model_file: models/montana/jefferson/models-by-gers/ac67d3c9-d6ca-46a4-b1e6-2682474693b3.gltf
index: models/montana/jefferson/index.yaml
anchor:
  lon: -111.9126299
  lat: 46.56813724285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000070000004cc79c676cfa5bc036621c12ad484740a5434c2e6bfa5bc0bf8ddebaac484740fa64202a68fa5bc0d943fb58c148474092f1834e63fa5bc07a6f0c01c0484740df8ecb1363fa5bc061270692c1484740ee85b82869fa5bc037d03241c34847404cc79c676cfa5bc036621c12ad484740
  bbox:
  - -111.9128665
  - 46.5677713
  - -111.9122972
  - 46.5684587
  index_anchor_offset_m: 17.78
---

# 77000819 — Child, W. C., Ranch

S of East Helena on SR 518, East Helena, Jefferson County, Montana.

Status **finished**. GERS `ac67d3c9-d6ca-46a4-b1e6-2682474693b3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77000819.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

SEVERE for ranch as a whole, good for shed: L-strip footprint 70m+21m legs matches text 230ft north + 70ft east stone walls. Parent should not present this as the octagonal house.

## Gaps

- COMPLEX: octagonal house/barn/cook house/granary/ice house NOT modelled - matched footprint is L-shaped shed only
- Lean-to roof slope approximated by vertex heights; inner openings undocumented in nomination, kept sparse
- No Overture height; 8ft stone wall from text, lean-to top estimated

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**77000819 W. C. Child Ranch - L-shaped shed (matched building only) — manual review**

Photo viewpoint compared: Photo4 barn + north end of shed; text dimensions. Nomination Text+Photos PDFs read/viewed 2026-12-24 (cache conflation/batch2/cache/77000819-Text.pdf, 77000819-Photos.pdf).

Iterations: Render1: roof fan-to-centroid read as flat cap. Render2: two lean-to slabs high at west/north stone walls sloping east/south.

Note: shared render() is a painter's-algorithm preview; diagonal wall triangles can cover openings in the PNG that are correctly placed in the glTF (depth-buffered viewers render them fine).

Remaining gaps: COMPLEX: house/barn/etc NOT modelled; footprint is shed (230ft+70ft legs match text); inner openings undocumented, sparse.

### Independent review (render3) — FIXED, FLAGGED SHED-ONLY (not a pass for the ranch)
Re-read Section 7: complex = octagonal house (20ft/side), cook house, granary, barn (100ft sq), ice house, and L-shaped shed (8ft stone wall 230ft north + 70ft east, lean-to roof east/south). Matched footprint legs match the SHED only. Viewed 5 photos (shed only at edge of photo4) vs render2. Largest: model had solid inner walls + invented doors/windows — a lean-to shed is open on the inner side. Fixed: stone walls only on outer/end edges, posts carry low inner roof edge, invented openings removed. Render3 viewed: open L lean-to on posts. FLAG: do not present as the octagonal house or ranch complex; house/barn/cook house/granary/ice house NOT modelled.
