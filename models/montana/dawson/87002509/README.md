---
nrhp_ref: '87002509'
nrhp_refs_all:
- '87002509'
name: McCone Residence
state: montana
county: Dawson
county_slug: dawson
city: Glendive
address: 218 W. Towne
gers_id: fccbebf2-8615-4353-94e0-4824c1eb16e3
status: finished
publishable: true
held_reason: null
lon: -104.71474428571427
lat: 47.10643042857142
eave_height_m: 5.0
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002509.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002509.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002509
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: Microsoft ML hexagon (11.85m SW front, ~9.5m deep, NE notch) is approximate;
    enclosed porch fills the L recess as photographed, model follows ML outline approx. with rear flat
    addition in the notch area.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87002509.py
model_file: models/montana/dawson/models-by-gers/fccbebf2-8615-4353-94e0-4824c1eb16e3.gltf
index: models/montana/dawson/index.yaml
anchor:
  lon: -104.71474428571427
  lat: 47.10643042857142
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000aaf3a8f8bf2d5ac079b0c56e9f8d4740ec3026fdbd2d5ac021cd58349d8d47405ed89aadbc2d5ac0a83462669f8d4740467c2766bd2d5ac031d0b52fa08d4740c95a43a9bd2d5ac09c86a8c29f8d47409e7939ecbe2d5ac09c525e2ba18d4740aaf3a8f8bf2d5ac079b0c56e9f8d4740
  bbox:
  - -104.714842
  - 47.10636
  - -104.714641
  - 47.106481
  index_anchor_offset_m: 4.21
---

# 87002509 — McCone Residence

218 W. Towne, Glendive, Dawson County, Montana.

Status **finished**. GERS `fccbebf2-8615-4353-94e0-4824c1eb16e3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002509.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- small L-shaped one-story residence with intersecting gable roof
- rear flat roof addition, enclosed front porch in L
- clapboard siding with end boards, and concrete foundation
- extending boxed eaves with raking cornice and frieze board
- Front window is paired sash with upper lights
- Front porch has flat roof

## Footprint mismatch

Minor: Microsoft ML hexagon (11.85m SW front, ~9.5m deep, NE notch) is approximate; enclosed porch fills the L recess as photographed, model follows ML outline approx. with rear flat addition in the notch area.

## Gaps

- Trees obscure much of both photo facades; porch screen detail and entry recess width interpreted
- Rear/SE fenestration inferred regular (not photographed)
- Colors inferred from B/W photos (pale clapboard)
- 1962 concrete-block rear garage excluded (separate, later)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
