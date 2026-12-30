---
nrhp_ref: '94000875'
nrhp_refs_all:
- '94000875'
name: Brice Apartments
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 228 2nd Ave. E.
gers_id: 4f31b1eb-0c63-413a-a2d6-348a32ddbf26
status: finished
publishable: true
held_reason: null
lon: -114.31029870588235
lat: 48.196685541176464
eave_height_m: 6.42
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000875.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000875.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000875
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: 'Minor: footprint ring used as-is in rotated local frame incl. N/S light-court recesses
    and west masonite addition; one ~0.8m SW-corner jog in the ML polygon simplified to a straight corner.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000875.py
model_file: models/montana/flathead/models-by-gers/4f31b1eb-0c63-413a-a2d6-348a32ddbf26.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31029870588235
  lat: 48.196685541176464
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000110000004a6a57d7d7935cc08a35012b2c194840ea47799cd8935cc0ed026f9230194840ba75edc1da935cc0e71725e82f194840666089acda935cc07115d56c2f194840839e72f1dc935cc0712f7ab82e1948400c546b06dd935cc029f345312f1948406a847ea6de935cc0a1b316b02e194840a6e4e665de935cc03cac263e2d1948408250830edf935cc09c864d092d19484082dd55b4de935cc0798890042b194840e25b5837de935cc037f5262b2b194840e8323509de935cc0eab93b212a194840e3c0502cdc935cc0d22fb6b52a194840cb958b42dc935cc0c6af0e362b194840eae51ce1d9935cc09611cdf22b194840b42e7fcfd9935cc0d243238e2b1948404a6a57d7d7935cc08a35012b2c194840
  bbox:
  - -114.3104893
  - 48.1965982
  - -114.3100489
  - 48.1967948
  index_anchor_offset_m: 4.24
---

# 94000875 — Brice Apartments

228 2nd Ave. E., Kalispell, Flathead County, Montana.

Status **finished**. GERS `4f31b1eb-0c63-413a-a2d6-348a32ddbf26`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000875.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The two-story building is constructed of orange and red brick
- windows are one-over-one-light wooden double-hung units with brick sills
- building has a flat roof with metal coping
- two-course header string below the firstfloor window sills, a row of soldiers above the basement
- on the front (east) elevation some rows of corbelled brick
- central entrance projects slightly, and the double French glass doors have a multi-paned transom

## Footprint mismatch

Minor: footprint ring used as-is in rotated local frame incl. N/S light-court recesses and west masonite addition; one ~0.8m SW-corner jog in the ML polygon simplified to a straight corner.

## Gaps

- Caption pages OCR-illegible; viewpoints identified from images
- North side fenestration mirrored from south (p.11) with variation - inferred
- Awning approximated as slab+sign panel, not arched
- Chimney total 7.7m photo-proportioned above 6.42m Overture parapet

## Judge / review summary

_No judge/review summary recorded in index.yaml._
